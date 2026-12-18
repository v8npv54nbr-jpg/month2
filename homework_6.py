class Streamer:
    def live(self):
        return "Запускаю стрим! Подписывайтесь, ставьте лайки!"

    def earn(self):
        return "Заработал 500 донатов за 2 часа"


class TikToker:
    def live(self):
        return "Снимаю трендовый тикток под песню месяца!"

    def viral(self):
        return "Набрал 3 миллиона просмотров за сутки!"


class Mutant:
    def live(self):
        return "Я... я свечусь в темноте... это мой вайб..."

    def superpower(self):
        return "Летаю и стреляю лазерами из глаз"

# Buster в первую очередь стример, поэтому Streamer идет первым
#live() возьмется у Streamer, так как он стоит первым
#Если поменять на (Mutant, Streamer), выйдет live() от Mutant про свечение
class Buster(Streamer, Mutant):
    def ultimate_content(self):
        return (f'Ночной эфир: {self.live()} '
                f'Всего: {self.earn()} '
                f'Способность: {self.superpower()}')

# Speed в первую очередь тиктокер, поэтому TikToker идет первым
#live() возьмется у TikToker, так как он стоит первым
#Если поменять на (Mutant, TikToker), выйдет live() от Mutant про свечение
class Speed(TikToker, Mutant):
    def ultimate_content(self):
        return (f'Новое видео: {self.live()} '
                f'{self.superpower()} '
                f'Популярность: {self.viral()}')

# Pixy в первую очередь стример, поэтому Streamer идет первым
#live() возьмется у Streamer, так как он стоит первым
#Если поменять на (TikToker, Streamer), выйдет live() от TikToker
class Pixy(Streamer, TikToker):
    def ultimate_content(self):
        return (f'Марафон подарков: {self.earn()} '
                f'Челлендж: {self.live()} '
                f'Популярность: {self.viral()}')


if __name__ == '__main__':
    for cls in (Buster, Speed, Pixy):
        obj = cls()
        print(cls.__name__)
        print(cls.mro())
        print(obj.live())
        print(obj.ultimate_content())
        print()
