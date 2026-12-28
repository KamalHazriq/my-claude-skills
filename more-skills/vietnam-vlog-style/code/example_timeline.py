# One line per shot, top to bottom = the order in the film. Copy to <work>/timeline.py and change.
#
#   clip(file, start, seconds, ...)      video. file = full name, or just the start of it ('IMG_0012')
#   photo(file, seconds, ...)            still photo
#   screen('grid' | 'card' | 'flash' | 'collage', seconds, ...)      full-screen graphic without a clip. flash = one friend for one beat, for short videos
#
# Words     main=[word1, word2, small lines]   title=[place, small line]   day=['day one', date]   corner=[place, small line]
#           label='1. black coffee'   score=['ali', '1/6']   big=[second, 'bonk'] (add a third number to move it down, away from a face)   cap='caption'
#           sub=[[from, to, 'exact words'], ...]    seconds inside this clip. Music goes quieter there by itself.
#           at=.6 title starts this many seconds in.    title=[place, line, 560] puts it lower on the screen.
# Picture   tr='w' whip in, 'z' zoom in   xf=1 soft fade in   fade=1 from black   out=1 to black   bw=1 black and white
#           speed=.6 slow motion, 5 fast   hold=2 freeze the last frame for 2 s   z=1, z2=1.1 slow zoom (tall ones only)
#           wide ones: fh=height on screen (405 to 900), vx=0 left .. 1 right   tall ones: oy=0 top .. 100 bottom
#           g='cinema', word='coffee.' black bars, needs 4 s or more     g='loading', word='vietnam' loading bar
#           loading bar over two clips: of=total seconds, lo=seconds already gone     zz=[[x, y]] floating z z z above a sleeping head     at= also delays day=
#           fix=dict(w=[1.02,1,.97], g=.95) small colour correction for one clip
# Sound     amb=.3 the clip's own sound (0 off, .1-.5 background, 1 speech)   fx=[[second,'slam',.4]]   (slam hit swish swish2 shutter, or a file)
#           music='A@12.5' song A from its second 12.5, runs until the next music=     music='' stops it     'A@+' carries on where A stopped
#           music='A>26.1' + drop=1 on a later clip: song second 26.1 lands exactly on that clip
#           nomusic=1 silence under this clip   quiet=2 music stops 2 s into the clip   lock=1 keep this exact length (don't move the cut to the beat)

MEDIA = [r'C:\path\to\the photos']                       # folders are searched, never changed
SONGS = {'A': r'..\music\walk song.mp3', 'B': r'..\music\sunny song.mp3', 'C': r'..\music\last song.mp3'}
CARDS = [                                                # cutouts made with: python kit/thumb.py cut photo.jpg cut/ali1.png
    dict(name='ali', strength='always on time', weakness='egg coffee', also='', photos=['cut/ali1.png', 'cut/ali2.png', 'cut/ali3.png', 'cut/ali4.png']),
    dict(name='abu', strength='finds the food', weakness='maps', photos=['cut/abu1.png', 'cut/abu2.png', 'cut/abu3.png']),
]

# cold open and title
clip('IMG_0001', 1.6, 4.3, sub=[[.35, 2.75, 'okay, see you there']], music='')
clip('IMG_0001', 5.9, 7.4, music='A@2.5')
clip('IMG_0002', 0, 5, main=['vietnam', 'trip', 'da nang & hội an<br>14 to 17 november 2026'])
# characters
screen('grid', 1.65, music='B@13.2')
for i in range(len(CARDS)): screen('card', 4.94, k=i)
# day one
clip('IMG_0003', 0, 2.6, g='loading', word='vietnam', music='B>16.2')
clip('IMG_0004', .4, 4.5, day=['day one', '14 november'], drop=1)
clip('IMG_0005', 7, 4.8, corner=['marble mountains', '14 november'], tr='w')
clip('IMG_0006', 3.5, 5.5, big=[2.6, 'bonk'], fh=640, vx=.9)
photo('IMG_0007', 3, cap='our driver')
# shopping and goodbye
screen('collage', 7.5, kind='quick', items=['IMG_0008', ('IMG_0009', 0), ('IMG_0010', 1.2), 'IMG_0011', 'IMG_0012'], words=['SUCCESSFUL', 'BARGAINING'], music='C@131.4')   # ('file', second) = moving tile
screen('collage', 24, items=['IMG_0013', 'IMG_0014', 'IMG_0015', 'IMG_0016', 'IMG_0017', 'IMG_0018', 'IMG_0019', 'IMG_0020', 'IMG_0021', 'IMG_0022'], words=['VIETNAM', '14–17 Nov 2026'], out=1)
