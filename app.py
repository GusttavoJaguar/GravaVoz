import sounddevice
from scipy.io.wavfile import write

fs=44100

second=int(input('Quantos segundos deseja gravar?: \n'))

print ('\nGravando...............\n')

record_voice = sounddevice.rec(int(second * fs), samplerate=fs, channels=2)

sounddevice.wait()

write('gravacao.wav', fs, record_voice)

print('Gravação finalizada!')