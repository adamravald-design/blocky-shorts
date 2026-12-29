"""Only on rough versions (DRAFT=1): a DRAFT stamp. finish_film.py calls draw(picture, number)."""
import os, runpy
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else 'projects/lost'; put=runpy.run_path(HERE+'/../deep/overlay.py',init_globals=dict(FONT=FONT))['put']
def draw(im,n):
    W,H=im.size; k=W/1080
    if os.environ.get('DRAFT'): put(im,'DRAFT',W*.13,H*.030,round(40*k),.85,(255,90,80))
    return im
