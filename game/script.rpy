# Вы можете расположить сценарий своей игры в этом файле.

# Определение персонажей игры.
define se = Character('Вахтерша', color="#c8ffc8")
define unknown = Character('???', color="#c8ffc8")
define unknown_kate = Character('Неизвестная девочка', color="#c8ffc8")
define k = Character('Катя', color="#c8ffc8")
define m = Character('Матвей', color="#c8ffc8")
define a = Character('Ева', color="#c8ffc8")
define t = Character('Педагог', color="#c8ffc8")

# Вместо использования оператора image можете просто
# складывать все ваши файлы изображений в папку images.
# Например, сцену bg room можно вызвать файлом "bg room.png",
# а eileen happy — "eileen happy.webp", и тогда они появятся в игре.

# Игра начинается здесь:
label start:

    scene bg black with dissolve
    play music "audio/wind.ogg" fadein 1.0

    "Что вы думаете о мистике? "

    "Ну, о мистике: о привидениях, монстрах, потустороннем?"

    "Концепция мистики появилась очень давно и всегда будоражила человеческий разум."
    
    "Кто-то верит в сверхъестественное, кто-то считает это чушью."
    
    "Ну а я…"
    
    "Давайте я лучше расскажу вам одну историю, а вы сами сделаете из нее выводы."
    
#Сцена 1: Вход в МВЕК
label scene1:
    
    scene bg entrance with dissolve
    play music "audio/crowd.ogg" fadein 1.0
    
    "Школьная программа 10 класса далась мне очень тяжело."
    
    "Нет нет, я закончил год без неудовлетворительных оценок, но перспектива пережить еще более тяжелый 11 класс меня пугала."
    
    "Решиться было нелегко, но я решил уйти из школы после 10 класса и поступить в Международный Восточно-Европейский Колледж."
    
    "..."
    
    "Знаете Международный Восточно-Европейский Колледж ужасно длинное название, давайте будем называть его МВЕК."
    
    unknown "Мне нужно сюда? Это МВЕК? Ну и странное у него расположение." 
    
    "Впрочем, несмотря на это, мне понравилось это причудливое здание, в которое будто бы впихнули мой колледж."
    
    "В этом что-то было."
    
    "Стоять перед входом и думать, кому вообще пришло в голову расположить колледж здесь можно было долго, но пора уже было решиться сделать первый шаг."

    stop music fadeout 1.0
    play sound "audio/steps.ogg" 
    
    scene bg security with dissolve
    
    "Внутри все было милее, чем снаружи. Все было очень даже опрятно, новый ремонт создавал впечатление, что все же я сделал правильный выбор."
    
    unknown "Извините, мне ведь сюда?" 
    
    se "Да-да, конечно."
    
    "Кто-то крикнул из-за спины"
    
    play sound "audio/find.ogg" 
    
    unknown_kate "ЭЭЭЭЭЭЙ! ТЫ ВЕДЬ НОВЕНЬКИЙ ДА?"
    
    "Я с удивлением развернулся."
    
    show ch_kate at Position(xalign=0.5, yalign=20.0) with dissolve
    
    play music "audio/mveu.ogg" fadein 1.0
    unknown "Д-да?"
    
    "Почему у нее такой взгляд?"
    
    unknown_kate "ЯПИ. Я тебя ждала! Ты же пришел к нам из 10 класса сразу на второй курс, да?"
    
    unknown "Типа того"
    
    unknown_kate "ХЕ-ХЕ. У меня глаз алмаз!"
    
    k "Я Катя, староста в нашей группе, приятно познакомиться, а как тебя зовут?"
    
    # Блок ввода имени
    python:
        player_name = renpy.input("Как тебя зовут?", length=20)
        
        player_name = player_name.strip()

        if not player_name:
            player_name = "Алекс"

    # Продолжение диалога. Переменная подставится автоматически.
    k "Значит [player_name]? Знаешь, а тебе подходит!"
    
    "Откуда в ней столько энергии?"
    
    player_name "Конечно приятно познакомиться, но мне еще нужно дойти до аудитории, поболтаем позже!"
    
    "Казалось, что она хотела мне что-то сказать, но я постарался удалиться побыстрее."
    
    "Моя интуиция подсказывала мне, что ей лучше не давать слишком много поводов, чтобы начать разговор."
    
    "Осталось только найти нужную аудиторию."
    
    stop music fadeout 1.0
    hide ch_kate with dissolve

#Сцена 2: Коридор    
label scene2:
    
    scene bg black with dissolve
    
    "Я зря ушёл от нее."
    
    "Лучше не глупить и не пытаться найти нужное место в МВЕК самостоятельно, когда вы попадаете туда в первый раз."
    
    "Коридоры переходили один в другой, а просторные холлы связывали их в единый лабиринт."
    
    "Огромный лабиринт расположился внутри этого здания, снаружи уже намекающего, что колледж сюда впихивали через силу."
    
    "Я несколько раз отчаивался найти выход, после чего получал новую надежду, чтобы потерять ее через один лестничный пролет."
    
    "И вот в конце концов, я зашел в абсолютный тупик."
    
    scene bg corridor with dissolve
    
    play music "audio/lamps.ogg" fadein 1.0
    
    player_name "Этот колледж что, бесконечен? Где здесь хотя бы выход?"
    
    "Ответом мне было лишь эхо."
    
    player_name "Я слишком молод, чтобы остаться в этом коридоре навсегда!"
    
    player_name "Эй тут кто-нибудь есть?!"
    
    show ch_kate at Position(xalign=0.5, yalign=20.0) with dissolve
    
    k "Ого, ты здесь? Наверное пришлось поплутать, да?"
    
    player_name "Катя?! Слава Богу, что ты здесь! Молю, скажи куда нам нужно?"
    
    k "Куда? Ну… в эту аудиторию."
    
    k "Ты очень смелый, раз решил найти путь сам. Обычно это заканчивается плохо: тут бегают волонтеры, оглашают коридоры криками."
    
    k "А ты все-таки нашел выход! Твою целеустремленность я очень ценю."
    
    "Мне хотелось сказать очень многое, но я просто молча вошел в указанную дверь."

    hide ch_kate
    with dissolve
    stop music fadeout 1.0
    play sound "audio/steps.ogg" 
    
#Сцена 3: Аудитория
label scene3:
    
    scene bg classroom with dissolve
    play ambient "audio/tension.ogg" fadein 1.0
    play sound "audio/crowd.ogg" fadein 1.0

    "Как тут шумно! Что происходит?"
    
    show ch_matvey at Position(xalign=0.2, yalign=1.0, yoffset=200)
    show ch_eva at Position(xalign=0.7, yalign=20.0, yoffset=200)
    
    stop sound 
    
    play sound "audio/shout.ogg"
    unknown "А я тебе говорю, что твой вариант не подходит! Как ему может быть 75?"
    
    play sound "audio/desk.ogg"
    play sound "audio/shout.ogg"
    unknown "Он же не выглядит на 75!"
    play sound "audio/desk.ogg"
    
    play sound "audio/shout.ogg"
    unknown "Выглядит или не выглядит, это задача! Математика говорит мне так!"

    stop ambient fadeout 2.0
    play music "audio/mveu.ogg" fadein 1.0
    
    hide ch_matvey
    hide ch_eva
    show ch_kate at Position(xalign=0.5, yalign=20.0)
    k "Матвей! Ева! Что за балаган? И где педагог?"
    
    hide ch_kate
    show ch_matvey at Position(xalign=0.2, yalign=1.0, yoffset=200)
    show ch_eva at Position(xalign=0.7, yalign=20.0, yoffset=200)
    m "Он видимо опять потерялся в колледже."
    
    play sound "audio/shout.ogg"
    a "Он мне абсолютную глупость пытается доказать! Я же чувствую, что ему 20!"
    
    play sound "audio/shout.ogg"
    m "Как ему может быть меньше чем сыну?!"
    
    play sound "audio/shout.ogg"
    a "Лучше твоих 75!"
    
    hide ch_matvey
    hide ch_eva
    show ch_kate at Position(xalign=0.5, yalign=20.0)
    k "Они довольно часто спорят, но обычно не так громко."
    
    k "[player_name], пригляди, чтобы они друг друга не убили"
    
    k "А я поищу бедного Макара Васильевича, а то у него клаустрофобия."
    
    play sound "audio/door.ogg"
    hide ch_kate
    with dissolve
    
    show ch_matvey at Position(xalign=0.2, yalign=1.0, yoffset=200)
    show ch_eva at Position(xalign=0.7, yalign=20.0, yoffset=200)
    with dissolve
    "Остаться с ними? Да она шутит."
    
    "Они кажется уже готовы ломать стулья."
    
    "Впрочем, да, их явно нужно отвлечь от споров."
    
    player_name "Привет, я [player_name], а вы получается Матвей и Ева, да?"
    
    a "Именно так!"
    
    m "Да, ты правильно услышал."
    
    player_name "А чем вы занимаетесь?"
    
    m "Тебе действительно интересно?"
    
    player_name "Да-а?"
    
    a "Мы группа ЗАГАДКА"
    
    player_name "То есть вы тайное общество, которое занимается загадочными делами?"
    
    m "Нет. Мы решаем загадки за деньги."
    
    m "Ты можешь прийти к нам с любой загадкой, а мы обещаем ее решить."
    
    m "Я же говорил тебе, что ЗАГАДКА только запутывает."
    
    play sound "audio/shout.ogg"
    a "Ты все равно ничего лучше не предложил!"
    
    a "Ну вот. Мы решаем загадки. Тайны. Прикасаемся к миру по ту сторону понимания"
    
    m "Обычно мы просто решаем загадки из газет."
    
    m "Иногда у нас просят проследить не изменяет ли кто-то кому то, но обычно мы отказываем."
    
    a "Вообщем Матвей у нас математик, а я отвечаю за мистику."
    
    player_name "Мистику?"
    
    a "Ну да, мистику. Я спец в сверхъестественном. Боги, вампиры, духи, доски Уиджи, Таро — я знаю об этом все!"
    
    m "Она верит в подкроватных гномиков."
    
    play sound "audio/shout.ogg"
    a "Ну, а как в них не верить?! Кто-то же ворует мои амулеты?"
    
    m "Один амулет. И тот был из сушеной трески."
    
    m "У тебя кот есть, как думаешь куда девалась сухая треска с твоей тумбы?"
    
    a "Подкроватные гномики!"
    
    play sound "audio/shout.ogg"
    player_name "А, ЧТО ВЫ СЕЙЧАС РЕШАЕТЕ?"
    
    a "Сейчас? Одну задачку."
    
    m "Вот, посмотри."
    
    hide ch_matvey
    hide ch_eva
    show ch table 
    with dissolve

    stop music fadeout 1.0
    with Pause(1.0)
    play music "audio/riddle.ogg" fadein 3.0
    "Загадка: Однажды сын спросил отца: «Сколько тебе лет?» Тот ответил: «Мне столько же сколько тебе и еще половина моего возраста.» Сколько лет отцу, если сыну 25?"

label ask_riddle:
    
    # Появляется поле для вво5да. Разрешены только цифры.
    $ player_answer = renpy.input("Сколько лет отцу?", allow="0123456789").strip()
    
    stop music fadeout 3.0
    # Если игрок ничего не ввел, приравниваем к нулю, чтобы код не выдал ошибку
    if not player_answer:
        $ player_answer = "0"

    # Проверка ответа
    if int(player_answer) == 50:
        jump riddle_correct
    else:
        jump riddle_wrong

label riddle_wrong:
    stop music
    play sound "audio/you not got it right.ogg"
    m "Чего? Это вообще не подходит." 
    a "Моя интуиция тоже несогласна" 
    "Да уж, что-то я сглупил, надо подумать получше."
    
    # Возвращаем игрока на начало вопроса
    jump ask_riddle

label riddle_correct:
    stop sound fadeout 1.0
    play sound "audio/you got it right.ogg"
    
    # Возвращаем персонажей на экран прямо поверх стола

    player_name "Отцу 50?"
    m "Что? …хм, слушай… подходит. Ева?"
    
    a "Не вижу никаких противоречий! На 50 вполне себе выглядит."

    scene bg classroom
    show ch_matvey at Position(xalign=0.2, yalign=1.0, yoffset=200)
    show ch_eva at Position(xalign=0.7, yalign=20.0, yoffset=200)
    with dissolve
    
    a "Отличная работа, [player_name]. Кажется ты хорошо раскалываешь загадки, а?" 
    
    player_name "Ну-у… у меня есть в этом некоторый опыт."
    
    play music "audio/mveu.ogg"
    a "Прекрасно! Значит теперь ты третий член нашего общества!"
    
    play sound "audio/shout.ogg"
    player_name "ЧЕГО?!"
    
    a "Все равно 2 человека — слишком мало, чтобы называться обществом."
    
    play sound "audio/shout.ogg"
    player_name "ЭЙ, Я НЕ СОГЛАШАЛСЯ!!!"
    
    a "Только тебе еще надо будет придумать, кто ты будешь в команде. Мистик и математик уже заняты!"
    
    play sound "audio/shout.ogg"
    player_name "ДА ЭЙ!"
    
    #Пропадают Ева и Матвей 
    hide ch_matvey
    hide ch_eva
    with dissolve
    
    play sound "audio/door.ogg"
    scene bg door 
    show ch_kate at Position(xalign=0.5, yalign=20.0)
    with dissolve
    
    k "А вот и я! Нашла бедного Макара Васильевича!"
    
    k "Он уже кажется смирился с смертью и молился."
    
    t "Можно было ограничиться тем, что ты меня нашла, Катя."
    
    k "А, ну да, простите пожалуйста!"
    
    t "Кхм-кхм, извините за мое опоздание, тема сегодняшней лекции…"
    
    hide ch_kate
    stop music fadeout 1.0
    scene bg black 
    with dissolve
    "И таким образом я поневоле стал членом общества ЗАГАДКА, еще не зная к чему это меня приведет."
    call credits from _call_credits
    
label credits:
    $ quick_menu = False
    window hide
    scene black with fade
    play music "audio/mveu.ogg" fadein 1.0

    show logo at truecenter:
        zoom 0.5
    pause 3.0
    hide logo with dissolve


    show text "КОМАНДА ECLIPSE" with dissolve
    pause 3.0
    hide text with dissolve

    show text "Капитан команды\n\nПлатунов Константин" with dissolve
    pause 3.0
    hide text with dissolve

    show text "Автор идеи\n\nЭльза Белова" with dissolve
    pause 3.0
    hide text with dissolve
    
    show text "Программирование\n\nПлатонов Владислав\nПлатунов Константин\nПляхтур Дмитрий" with dissolve
    pause 3.0
    hide text with dissolve
    
    show text "Дизайн\n\nПанаев Артем\nБурганов Данияр" with dissolve
    pause 3.0
    hide text with dissolve
    
    show text "Реклама\n\nХудаёрова Муаззам\nБелова Эльза" with dissolve
    pause 3.0
    hide text with dissolve

    show text "Торговое дело\n\nНаумова Виктория" with dissolve
    pause 3.0
    hide text with dissolve
    
    show text "Использованные треки\n\nOn your way — Hiroshi Okubo\nSuspense — Masakazu Sugimori\nIngame 2 — Abyss" with dissolve
    pause 3.0
    hide text with dissolve

    show text "СПАСИБО ЗА ПРОХОЖДЕНИЕ!" with dissolve
    pause 4.0
    # Делаем финальное затухание текста перед выходом
    hide text with dissolve
    
    # Небольшая пауза в полной темноте перед выходом в меню
    pause 1.0

    # Включаем меню обратно для следующего запуска
    stop music
    $ quick_menu = True
    
    # ЖЕСТКИЙ СБРОС В ГЛАВНОЕ МЕНЮ (без подтверждения)
    $ MainMenu(confirm=False)()