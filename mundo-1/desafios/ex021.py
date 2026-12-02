'''021: Faça um programa em Python que abra e reproduza o áudio de um arquivo MP3.'''

from playsound3 import playsound
from pathlib import Path

musica = Path(__file__).parent/'ex021.mp3'

print('Iniciando reprodução')
playsound(str(musica), block=True)
print('Reprodução Finalizada')