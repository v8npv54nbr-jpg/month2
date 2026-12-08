from abc import ABC, abstractmethod
class File(ABC):
    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def get_file_info(self):
        pass

class TextFile(File):
    def open(self):
        print('Открывается текстовый файл')
    def get_file_info(self):
       print('Тип: TXT')

class ImageFile(File):
    def open(self):
        print('Открывается изображение...')
        print(r"""  /\_/\
 ( o.o )
  > ^ <""")

    def get_file_info(self):
        print('Тип: JPG')

class AudioFile(File):
    def open(self):
        print('Воспроизводится аудиофайл...')
    def get_file_info(self):
        print('Тип: MP3')

class VideoFile(File):
    def open(self):
        print('Воспроизводим видеофайл...')
    def get_file_info(self):
        print('Тип: MP4')

files = [
    TextFile(),
    ImageFile(),
    AudioFile(),
    VideoFile()
]

for file in files:
    file.open()
    file.get_file_info()

#file = File() выдает ошибку, потому что это абстрактный класс и он не может использоваться для создания объектов напрямую

#class ArchiveFile(File):
#    def open(self):
#        print('Открываем архив...')

#archive = ArchiveFile() выдает ошибку, потому что класс ArchiveFile унаследовал два метода, а реализован был только один








