# Auditions du conteur : même passage, plusieurs voix.
from voix import *
T="Afi est entrée dans le feu… pour sauver le cahier de sa dette. Les frères de sa mère emportent tout. Même les marmites."
C=[('1_Anas','wxX1zp8rC9O7uv8oWrZo'),('2_Mbayo','W7cPrdsmulsYkUzeQZYe'),('3_Stephane','sPouSgRM4ZNROhCUpYVD'),('4_Seny','Lh7TnIXqMEb0Y9PSWvyX'),('5_Abi','XTAYpp1U7l1afYLNuHII')]
for n,i in C:
    f=f'{ICI}/voix/conteurs/{n}.mp3'
    if not os.path.exists(f):open(f,'wb').write(payer('audition '+n,len(T),f'text-to-speech/{i}?output_format=mp3_44100_192',dict(text=T,model_id='eleven_v3',language_code='fr',voice_settings=dict(stability=.5)),True))
