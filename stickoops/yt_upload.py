# StickOops YouTube upload helper - paste into COMPOSIO_REMOTE_WORKBENCH (session "full").
#
# What works (15 Dec 2026):
#   * Composio's YOUTUBE_UPLOAD_VIDEO broke all 3 video uploads ("Upload failed: Can't process file") although
#     the files were standard MP4s and the S3 copy was byte-identical. Its file transfer itself is fine (the banner
#     tool got the same bytes), so the bug is in the video tool - maybe only for bigger files.
#   * YouTube's own resumable upload works: start the session through the Composio proxy, then PUT the bytes
#     straight to the session URL. Processed in ~30 s.
#   * BUT the proxy ALWAYS uses the DEFAULT YouTube connection - an 'account' field is ignored (tested). On 15 Dec
#     the default changed to youtube_untied-chippy ("BLOODLINE channel", NYXORA, UCdObVuUpfT0ZtGPYdhXsIEw), which
#     is not ours: NEVER touch it. check_channel() stops any proxy write unless the default is StickOops.
#   * Account-pinned tools (run_composio_tool(..., account=ACCOUNT)) always reach StickOops: use them for reads.
#
# Channel: StickOops_0o0, @stickoops-0o0-x, UCXHIuTQVuYRxW3shnrk-Syg, Composio account youtube_frow-patmos.
# NEVER use this for anything IFVERSE (youtube_lemon-puya) or BLOODLINE (youtube_untied-chippy).
import os
import time

import requests

ACCOUNT = 'youtube_frow-patmos'
CHANNEL = 'UCXHIuTQVuYRxW3shnrk-Syg'
PX = os.environ.get('BACKEND_URL', 'https://backend.composio.dev') + '/api/v3/tool_router/internal/proxy_execute'


def px(method, endpoint, params=None, headers=None, body=None):
    """Composio proxy call. It runs as the DEFAULT YouTube connection, whatever account you name.
    Returns (http_code, dict with 'data', 'status' and 'headers'). Writes only after check_channel()."""
    payload = {'toolkit_slug': 'youtube', 'endpoint': endpoint, 'method': method}
    prm = [{'name': k, 'value': str(v), 'type': 'query'} for k, v in (params or {}).items()]
    prm += [{'name': k, 'value': str(v), 'type': 'header'} for k, v in (headers or {}).items()]
    if prm:
        payload['parameters'] = prm
    if body is not None:
        payload['body'] = body
    r = requests.post(PX, json=payload, headers={'Content-Type': 'application/json'}, timeout=120)
    try:
        return r.status_code, r.json()
    except Exception:
        return r.status_code, {'raw': r.text[:500]}


def default_channel():
    c, rd = px('GET', 'https://www.googleapis.com/youtube/v3/channels', params={'part': 'id,snippet', 'mine': 'true'})
    items = (rd.get('data') or {}).get('items') or []
    return [(it.get('id'), (it.get('snippet') or {}).get('title')) for it in items]


def check_channel():
    """Stop unless the proxy's default YouTube connection is the StickOops channel."""
    got = default_channel()
    assert [g[0] for g in got] == [CHANNEL], ('proxy default is not StickOops - do not write through it', got)


def _items(res):
    d = (res or {}).get('data', {})
    d = d.get('response_data', d)
    return d.get('items') or []


def list_uploads(n=10):
    """Newest uploads as 'videoId | title' (failed ones show as 'Deleted video'). Account-pinned."""
    res, err = run_composio_tool('YOUTUBE_LIST_CHANNEL_VIDEOS', {'mine': True, 'part': 'snippet', 'maxResults': n},
                                 account=ACCOUNT)
    out = []
    for it in _items(res):
        sn = it.get('snippet') or {}
        out.append((sn.get('resourceId') or {}).get('videoId', '') + ' | ' + sn.get('title', ''))
    return out


def video_status(video_id):
    """Status dict of one StickOops video (account-pinned), or None if YouTube hides it (failed/deleted)."""
    res, err = run_composio_tool('YOUTUBE_GET_VIDEO_DETAILS_BATCH',
                                 {'id': [video_id], 'parts': ['status', 'processingDetails', 'statistics']},
                                 account=ACCOUNT)
    items = _items(res)
    return items[0].get('status') if items else None


def upload(video_bytes, title, description, tags, privacy='private', publish_at=None, category='23'):
    """Resumable upload with full metadata (needs the proxy default to be StickOops - check_channel() checks).
    publish_at 'YYYY-MM-DDTHH:MM:SSZ' schedules it (forces private)."""
    check_channel()
    status = {'privacyStatus': privacy, 'selfDeclaredMadeForKids': False, 'embeddable': True,
              'license': 'youtube', 'publicStatsViewable': True}
    if publish_at:
        status['privacyStatus'] = 'private'
        status['publishAt'] = publish_at
    meta = {'snippet': {'title': title, 'description': description, 'tags': tags, 'categoryId': category,
                        'defaultLanguage': 'en', 'defaultAudioLanguage': 'en'},
            'status': status}
    c, rd = px('POST', 'https://www.googleapis.com/upload/youtube/v3/videos',
               params={'uploadType': 'resumable', 'part': 'snippet,status'},
               headers={'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(len(video_bytes))},
               body=meta)
    loc = {k.lower(): v for k, v in (rd.get('headers') or {}).items()}.get('location')
    if not loc:
        raise RuntimeError(('upload session not started', c, rd.get('status'), str(rd.get('error'))[:300]))
    r = requests.put(loc, data=video_bytes, headers={'Content-Type': 'video/mp4'}, timeout=170)
    r.raise_for_status()
    return r.json()['id']


def upload_via_tool(local_path, title, description, tags, privacy='private', category='23'):
    """Fallback when the proxy default is not StickOops: Composio's own tool (account-pinned).
    It broke 16-28 MB files on 15 Dec - always confirm with wait_processed(). It cannot set publishAt:
    upload private, then make_public(video_id) at the slot (e.g. from the 05:20 posting task)."""
    up, err = upload_local_file(local_path)
    key = up.get('s3key') if isinstance(up, dict) else None
    if not key:
        raise RuntimeError(('staging failed', err))
    res, err = run_composio_tool('YOUTUBE_UPLOAD_VIDEO', {
        'title': title, 'description': description, 'tags': tags, 'categoryId': category, 'privacyStatus': privacy,
        'videoFilePath': {'name': os.path.basename(local_path), 'mimetype': 'video/mp4', 's3key': key}}, account=ACCOUNT)
    d = (res or {}).get('data', {}).get('response_data', {})
    if not d.get('id'):
        raise RuntimeError(('upload failed', str(err)[:300]))
    return d['id']


def make_public(video_id):
    return run_composio_tool('YOUTUBE_UPDATE_VIDEO', {'video_id': video_id, 'privacy_status': 'public'}, account=ACCOUNT)


def wait_processed(video_id, tries=10, every=12):
    """Status dict once processed/failed/rejected; None means it never showed up (= failed upload)."""
    for _ in range(tries):
        time.sleep(every)
        st = video_status(video_id)
        if st and st.get('uploadStatus') in ('processed', 'failed', 'rejected'):
            return st
    return None


# Daily run:
#   raw = 'https://raw.githubusercontent.com/raaidhmoney-cmd/stickoops-videos/main/'
#   vb = requests.get(raw + 'ep04/stickoops_ep04.mp4', timeout=120).content
#   print(list_uploads())                      # never upload twice: look for the title first
#   print(default_channel())                   # is the proxy default StickOops?
#   A) default is StickOops: vid = upload(vb, yt_title, yt_description, yt_tags, publish_at=slot_utc)
#   B) it is not: write vb to /home/user/so/epNN.mp4, vid = upload_via_tool(path, ...) (private), and have the
#      05:20 posting task call make_public(vid) at the slot.
#   print(vid, wait_processed(vid))            # must say uploadStatus 'processed'
#   If B fails too ("Can't process file"), send the user the 1080p file with the title/description/tags so they
#   can upload and schedule it in the YouTube app, and say why. A failed upload cannot be deleted through the API.
