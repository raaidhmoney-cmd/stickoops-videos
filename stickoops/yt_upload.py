# StickOops YouTube upload helper - paste into COMPOSIO_REMOTE_WORKBENCH (session "full").
#
# Why: Composio's YOUTUBE_UPLOAD_VIDEO broke all 3 uploads on 15 Dec 2026 ("Upload failed: Can't process
# file") although the files were standard MP4s and the S3 copy was byte-identical. YouTube's own resumable
# upload works: start the session through the Composio proxy (it adds the OAuth of the pinned account),
# then PUT the bytes straight to the session URL. Processed in about 30 s.
#
# Channel: StickOops_0o0, @stickoops-0o0-x, UCXHIuTQVuYRxW3shnrk-Syg, Composio account youtube_frow-patmos.
# NEVER use this for anything IFVERSE.
import os
import time

import requests

ACCOUNT = 'youtube_frow-patmos'
CHANNEL = 'UCXHIuTQVuYRxW3shnrk-Syg'
PX = os.environ.get('BACKEND_URL', 'https://backend.composio.dev') + '/api/v3/tool_router/internal/proxy_execute'


def px(method, endpoint, params=None, headers=None, body=None, account=ACCOUNT):
    """Composio proxy call pinned to the StickOops YouTube account.
    Returns (http_code, dict with 'data', 'status' and 'headers')."""
    payload = {'toolkit_slug': 'youtube', 'endpoint': endpoint, 'method': method, 'account': account}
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


def check_channel():
    """Stop unless the pinned account is the StickOops channel."""
    c, rd = px('GET', 'https://www.googleapis.com/youtube/v3/channels', params={'part': 'id', 'mine': 'true'})
    ids = [it.get('id') for it in ((rd.get('data') or {}).get('items') or [])]
    assert ids == [CHANNEL], ('wrong YouTube channel, stop', ids)


def list_uploads(n=10):
    """Newest uploads as 'videoId | title' (failed ones show as 'Deleted video')."""
    c, rd = px('GET', 'https://www.googleapis.com/youtube/v3/playlistItems',
               params={'part': 'snippet', 'playlistId': 'UU' + CHANNEL[2:], 'maxResults': n})
    out = []
    for it in ((rd.get('data') or {}).get('items') or []):
        sn = it.get('snippet') or {}
        out.append((sn.get('resourceId') or {}).get('videoId', '') + ' | ' + sn.get('title', ''))
    return out


def upload(video_bytes, title, description, tags, privacy='private', publish_at=None, category='23'):
    """Resumable upload with full metadata. publish_at 'YYYY-MM-DDTHH:MM:SSZ' schedules it (forces private)."""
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


def wait_processed(video_id, tries=10, every=12):
    """Status dict once processed/failed/rejected; None means it never showed up (= failed upload)."""
    for _ in range(tries):
        time.sleep(every)
        c, rd = px('GET', 'https://www.googleapis.com/youtube/v3/videos',
                   params={'part': 'status,processingDetails', 'id': video_id})
        items = (rd.get('data') or {}).get('items') or []
        if not items:
            continue  # failed uploads are hidden from videos.list
        st = items[0].get('status', {})
        if st.get('uploadStatus') in ('processed', 'failed', 'rejected'):
            return st
    return None


# Example (daily run):
#   raw = 'https://raw.githubusercontent.com/raaidhmoney-cmd/stickoops-videos/main/'
#   vb = requests.get(raw + 'ep04/stickoops_ep04.mp4', timeout=120).content
#   print(list_uploads())            # never upload twice: look for the title first
#   vid = upload(vb, yt_title, yt_description, yt_tags, publish_at='2026-12-17T00:00:00Z')
#   print(vid, wait_processed(vid))  # must say uploadStatus 'processed'
# A failed upload cannot be deleted through the API (404); only the owner can delete it in the app.
