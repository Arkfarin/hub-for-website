from pathlib import Path
from html import escape
from urllib.parse import urlencode
import os, json, datetime

ROOT = Path(__file__).resolve().parents[1]
HOME_HERO_IMAGE = (
    "https://www.kiz.ru/upload/medialibrary/880/nehl287e1nbrflmmh5eukc80blyx0ljx.jpg"
)
PHOTOS = {
    "hero": "photo-1727199433231-346fd8101839",
    "nude": "photo-1610992015762-45dca7fa3a85",
    "french": "photo-1680540441735-2cdc020037c8",
    "french2": "photo-1680540555907-c99c665a20b7",
    "rose": "photo-1519014816548-bf5fe059798b",
    "sparkle": "photo-1607779097040-26e80aa78e66",
    "red": "photo-1748163432725-454f46f68340",
    "hands": "photo-1632345031435-8727f6897d53",
    "interior": "photo-1652869122685-c7792ef56ee2",
    "polish": "photo-1652869122540-65ca34c3095f",
}


def img(name, w=900):
    return f"https://images.unsplash.com/{PHOTOS[name]}?auto=format&fit=crop&w={w}&q=83"


TRANSLATIONS = {
    "ru": {
        "language": "Русский",
        "nav": ["Главная", "Услуги", "Идеи дизайна", "О студии", "Запись"],
        "book": "Записаться",
        "top": "Маленькие детали — большая любовь к себе",
        "skip": "Перейти к содержимому",
        "scroll": "Листайте вниз",
        "more": "Подробнее",
        "discover": "Идеи дизайна",
        "viewAll": "Все услуги",
        "viewGallery": "Смотреть идеи",
        "from": "от",
        "som": "сом",
        "minutes": "мин",
        "pageNotFound": "Страница не найдена",
        "homeLabel": "На главную",
        "heroTag": "NAIL ART & SELF-CARE",
        "heroTitle": "Красота в <em>каждой детали.</em>",
        "heroDesc": "Пространство для тебя, твоего настроения и безупречного маникюра. Твой маленький ритуал "
        "красоты начинается здесь.",
        "heroStamp": "a little<br>me time",
        "marquee": [
            "BEAUTY IN DETAILS",
            "YOUR NAILS, YOUR STORY",
            "A LITTLE SELF-LOVE",
            "NAILE STUDIO",
        ],
        "introTag": "WELCOME TO NAILE",
        "introTitle": "Время <em>для себя.</em>",
        "introBody": "Мы верим, что настоящая красота живёт в деталях. В мягких оттенках, аккуратных линиях и том "
        "самом чувстве, когда смотришь на свои руки и улыбаешься.",
        "introBody2": "Naile Studio — эстетика, забота и внимание к твоему индивидуальному стилю. Без спешки. С "
        "любовью к каждому движению.",
        "introQuote": "«Немного красоты — каждый день, только для себя.»",
        "introLink": "Наша философия",
        "introSeal": "made with<br>love",
        "serviceTag": "OUR SIGNATURE SERVICES",
        "serviceTitle": "Искусство <em>прикосновений.</em>",
        "serviceDesc": "От лаконичной классики до смелого дизайна. Выбери то, что подходит именно тебе.",
        "galleryTag": "NAIL INSPIRATION",
        "galleryTitle": "Вдохновение <em>в деталях.</em>",
        "galleryDesc": "Открой для себя палитру оттенков, форм и деталей. Может быть, здесь найдётся твой "
        "следующий любимый дизайн.",
        "promiseTag": "WHY NAILE",
        "promiseTitle": "Здесь всё <em>о тебе.</em>",
        "promiseDesc": "Мы продумываем каждый момент, чтобы твой визит стал любимой частью дня.",
        "promises": [
            (
                "01",
                "Забота в деталях",
                "От приветствия до последнего штриха — внимание к твоему комфорту и пожеланиям.",
            ),
            (
                "02",
                "Красота со смыслом",
                "Подбираем форму, цвет и дизайн, которые дополняют именно твой образ.",
            ),
            (
                "03",
                "Время для себя",
                "Тихий beauty-ритуал, в котором не нужно никуда спешить.",
            ),
        ],
        "ctaTag": "YOUR BEAUTY MOMENT",
        "ctaTitle": "Готова к <em>новому образу?</em>",
        "ctaDesc": "Выбери любимый дизайн и отправь заявку. Всё остальное обсудим вместе.",
        "ctaButton": "Хочу записаться",
        "servicesHeroTag": "NAILE / THE MENU",
        "servicesHeroTitle": "Маленькие ритуалы <em>большой красоты.</em>",
        "servicesHeroDesc": "Услуги, созданные для того, чтобы подчеркнуть твою индивидуальность — в любом "
        "настроении.",
        "servicesListTag": "THE SERVICES",
        "servicesListTitle": "Выбери <em>своё.</em>",
        "servicesListDesc": "Подбери маникюр по настроению: от естественной классики до выразительного дизайна.",
        "bookService": "Выбрать услугу",
        "filters": {
            "all": "Все услуги",
            "classic": "Маникюр",
            "coating": "Покрытие",
            "design": "Дизайн",
            "care": "Уход",
        },
        "services": [
            (
                "classic",
                "Классический маникюр",
                "Аккуратная форма, уход за кутикулой и безупречный натуральный вид.",
                650,
                45,
            ),
            (
                "classic",
                "Комбинированный маникюр",
                "Точная обработка и эстетичный результат с учётом особенностей ногтей.",
                800,
                60,
            ),
            (
                "coating",
                "Маникюр + гель-лак",
                "Стойкое покрытие, ровный цвет и выразительный блеск.",
                1250,
                90,
            ),
            (
                "coating",
                "Укрепление ногтей",
                "Дополнительная прочность и естественная форма для комфортной носки.",
                450,
                30,
            ),
            (
                "design",
                "Френч / nail art",
                "Тонкие линии, нежные детали или дизайн под твоё вдохновение.",
                350,
                30,
            ),
            (
                "care",
                "SPA-уход для рук",
                "Мягкое обновление, увлажнение и ощущение заботы.",
                600,
                40,
            ),
        ],
        "faqTag": "A LITTLE MORE",
        "faqTitle": "Вопросы и <em>ответы.</em>",
        "faq": [
            (
                "Сколько времени занимает маникюр?",
                "Обычно от 45 до 120 минут, в зависимости от выбранной услуги, покрытия и сложности дизайна.",
            ),
            (
                "Можно ли прийти со своим референсом?",
                "Конечно! Сохрани понравившийся дизайн и покажи его при записи. Возможность исполнения и "
                "стоимость уточняются индивидуально.",
            ),
            (
                "Как оформить запись?",
                "Выбери услугу, укажи дату и удобное время, затем отправь подготовленное сообщение через "
                "WhatsApp.",
            ),
            (
                "От чего зависит стоимость?",
                "Итоговая цена может зависеть от выбранной процедуры, сложности дизайна и дополнительных "
                "пожеланий.",
            ),
        ],
        "galleryHeroTag": "THE LOOKBOOK",
        "galleryHeroTitle": "Твоя следующая <em>идея.</em>",
        "galleryHeroDesc": "Нежный нюд, выразительный цвет или любимый френч — выбирай настроение для своего "
        "нового маникюра.",
        "galleryFilter": {
            "all": "Все",
            "nude": "Нюд",
            "french": "Френч",
            "art": "Дизайн",
            "bold": "Яркие",
        },
        "galleryItems": [
            ("nude", "Нежный нюд"),
            ("french", "Новый френч"),
            ("bold", "Berry mood"),
            ("art", "Мягкий акцент"),
            ("french", "Тонкие линии"),
            ("bold", "Красный акцент"),
            ("nude", "Natural glow"),
            ("art", "Сияющие детали"),
            ("french", "Pure elegance"),
        ],
        "lightboxHint": "Листайте стрелками или нажмите Esc",
        "aboutHeroTag": "A NOTE FROM NAILE",
        "aboutHeroTitle": "Красота начинается <em>с ощущения.</em>",
        "aboutHeroDesc": "В Naile Studio мы любим вещи, которые не требуют лишних слов: спокойную атмосферу, "
        "точные детали и момент заботы о себе.",
        "aboutTag": "OUR PHILOSOPHY",
        "aboutTitle": "Больше чем <em>маникюр.</em>",
        "aboutBody": "Хочется, чтобы здесь можно было выдохнуть, отложить дела и посвятить время себе. Наш подход "
        "строится вокруг простых вещей: аккуратной работы, уважения к твоим желаниям и любви к "
        "эстетике.",
        "aboutBody2": "В каждом образе есть свой характер. Именно поэтому мы уделяем внимание гармонии формы, "
        "цвета и деталей — чтобы маникюр становился естественным продолжением твоего стиля.",
        "reviewCtaTag": "YOUR STORY",
        "reviewCtaTitle": "Уже были <em>у нас?</em>",
        "reviewCtaDesc": "После визита поделись впечатлениями. Нам важно твоё мнение.",
        "reviewCtaButton": "Оставить отзыв",
        "reviewsTag": "KIND WORDS",
        "reviewsTitle": "Ваши <em>тёплые слова.</em>",
        "reviewsDesc": "Отзывы посетителей Naile Studio.",
        "reviewsLoading": "Загружаем новые отзывы…",
        "reviewsUnavailable": "Новые отзывы временно недоступны.",
        "reviewFormTag": "AFTER YOUR VISIT",
        "reviewFormTitle": "Поделись <em>впечатлениями.</em>",
        "reviewFormDesc": "Уже была у нас на маникюре? Расскажи, как всё прошло.",
        "reviewFormName": "Твоё имя",
        "reviewFormNamePlaceholder": "Как к тебе обращаться",
        "reviewFormRating": "Оценка",
        "reviewFormRatingSuffix": "из 5",
        "reviewFormRatingPlaceholder": "Выбери оценку",
        "reviewFormText": "Твой отзыв",
        "reviewFormTextPlaceholder": "Что понравилось? Что можно улучшить?",
        "reviewFormPublish": "Разрешаю опубликовать отзыв на сайте студии.",
        "reviewFormSubmit": "Отправить отзыв",
        "reviewFormNote": "После отправки отзыв сразу появится на странице «О студии».",
        "reviewSubmitting": "Публикуем отзыв…",
        "reviewSendError": "Не удалось опубликовать отзыв. Проверь соединение и попробуй ещё раз.",
        "reviewNameError": "Укажи имя (не менее 2 символов).",
        "reviewTextError": "Напиши отзыв хотя бы из 10 символов.",
        "aboutBand": [
            ("Точность", "Внимание к форме, покрытию и маленьким деталям."),
            ("Комфорт", "Спокойная атмосфера и приятный ритм посещения."),
            ("Индивидуальность", "Решения, которые сочетаются с твоим характером."),
        ],
        "aboutDetailTag": "THE FEELING",
        "aboutDetailTitle": "Красиво. Спокойно. <em>По-твоему.</em>",
        "aboutDetailBody": "Будь то полупрозрачный нюд, изящный френч или смелый оттенок — важнее всего чувство, "
        "с которым ты уходишь. Мы хотим, чтобы оно было особенным.",
        "contactHeroTag": "LET’S MEET",
        "contactHeroTitle": "Твой момент красоты <em>рядом.</em>",
        "contactHeroDesc": "Расскажи, какой маникюр тебе хочется, а мы поможем с деталями записи.",
        "contactFormTag": "REQUEST AN APPOINTMENT",
        "contactFormTitle": "Запись <em>на маникюр.</em>",
        "contactFormDesc": "Выбери услугу, дату и удобное время — и отправь заявку прямо в WhatsApp.",
        "fieldName": "Как тебя зовут",
        "fieldPhone": "Номер телефона",
        "fieldService": "Услуга",
        "fieldDate": "Желаемая дата",
        "fieldTime": "Удобное время",
        "fieldComment": "Пожелания к дизайну",
        "fieldPlaceholderName": "Твоё имя",
        "fieldPlaceholderPhone": "+996 700 000 000",
        "fieldPlaceholderComment": "Цвет, длина, референс или другие пожелания…",
        "fieldSelect": "Выбери услугу",
        "fieldSelectTime": "Выбери время",
        "fieldNote": "Откроется WhatsApp с готовым сообщением. Останется только нажать «Отправить».",
        "submit": "Записаться",
        "messageTemplate": "Здравствуйте! Меня зовут {name}, и я хотел(а) бы записаться на {service} {date} в {time}.",
        "messagePhoneLabel": "Телефон для связи",
        "messageNoteLabel": "Пожелания к дизайну",
        "phoneError": "Укажи номер телефона (не менее 7 цифр).",
        "contactAsideTag": "THREE SIMPLE STEPS",
        "contactAsideTitle": "Всё просто.",
        "contactAsideDesc": "От любимого дизайна до записи — несколько простых шагов.",
        "addressLabel": "Выбери услугу",
        "addressValue": "Маникюр, покрытие, дизайн или уход — подбери своё.",
        "hoursLabel": "Укажи детали",
        "hoursValue": "Выбери дату, время и поделись пожеланиями к дизайну.",
        "phoneLabel": "Отправь заявку",
        "phoneValue": "Отправь сообщение в WhatsApp — и мы обсудим детали.",
        "footerTagline": "Немного заботы о себе — в каждом штрихе.",
        "footerExplore": "Навигация",
        "footerContact": "На связи",
        "footerNote": "Немного вдохновения",
        "footerNoteText": "Выбирай оттенки, пробуй новое и находи красоту в простых деталях.",
        "footerBottom": "Создано с вниманием к деталям",
        "footerRights": "© 2026 Naile Studio. Все права защищены.",
    },
    "ky": {
        "language": "Кыргызча",
        "nav": [
            "Башкы бет",
            "Кызматтар",
            "Дизайн идеялары",
            "Студия жөнүндө",
            "Жазылуу",
        ],
        "book": "Жазылуу",
        "top": "Кичинекей деталдар — өзүңүзгө болгон чоң сүйүү",
        "skip": "Негизги мазмунга өтүү",
        "scroll": "Төмөн карай",
        "more": "Кененирээк",
        "discover": "Дизайн идеялары",
        "viewAll": "Бардык кызматтар",
        "viewGallery": "Идеяларды көрүү",
        "from": "баштап",
        "som": "сом",
        "minutes": "мүн",
        "pageNotFound": "Баракча табылган жок",
        "homeLabel": "Башкы бетке",
        "heroTag": "NAIL ART & SELF-CARE",
        "heroTitle": "Сулуулук <em>ар бир деталда.</em>",
        "heroDesc": "Сизге, маанайыңызга жана кемчиликсиз маникюрга арналган мейкиндик. Сулуулукка кам көрүү ушул "
        "жерден башталат.",
        "heroStamp": "өзүңүзгө<br>убакыт",
        "marquee": [
            "АР БИР ДЕТАЛДА СУЛУУЛУК",
            "СИЗДИН СТИЛИҢИЗ",
            "ӨЗҮҢҮЗГӨ КАМ КӨРҮҢҮЗ",
            "NAILE STUDIO",
        ],
        "introTag": "WELCOME TO NAILE",
        "introTitle": "Өзүңүзгө <em>убакыт.</em>",
        "introBody": "Чыныгы сулуулук майда-барат нерселерде жашайт деп ишенебиз. Назик түстөрдө, так сызыктарда "
        "жана колуңузду карап жылмайган ошол көз ирмемде.",
        "introBody2": "Naile Studio — эстетика, камкордук жана жеке стилиңизге көңүл буруу. Шашпай. Ар бир "
        "кыймылды сүйүү менен.",
        "introQuote": "«Күн сайын өзүңүз үчүн бир аз сулуулук.»",
        "introLink": "Биздин философия",
        "introSeal": "сүйүү<br>менен",
        "serviceTag": "OUR SIGNATURE SERVICES",
        "serviceTitle": "Назиктик <em>өнөрү.</em>",
        "serviceDesc": "Жөнөкөй классикадан өзгөчө дизайнга чейин. Өзүңүзгө жакканын тандаңыз.",
        "galleryTag": "NAIL INSPIRATION",
        "galleryTitle": "Ар бир деталда <em>шыктануу.</em>",
        "galleryDesc": "Түстөрдүн, формалардын жана майда деталдардын дүйнөсүн ачыңыз. Балким, кийинки сүйүктүү "
        "дизайныңыз ушул жерде.",
        "promiseTag": "WHY NAILE",
        "promiseTitle": "Баары <em>сиз үчүн.</em>",
        "promiseDesc": "Студияга келүү күнүңүздүн эң жагымдуу бөлүгү болушу үчүн ар бир учурду ойлонобуз.",
        "promises": [
            (
                "01",
                "Деталдарга камкордук",
                "Саламдашуудан акыркы штрихке чейин — сиздин ыңгайлуулугуңузга көңүл бурабыз.",
            ),
            (
                "02",
                "Маанилүү сулуулук",
                "Сиздин образыңызга ылайык форма, түс жана дизайн тандайбыз.",
            ),
            ("03", "Өзүңүзгө убакыт", "Эч жакка шашпаган тынч сулуулук учуру."),
        ],
        "ctaTag": "YOUR BEAUTY MOMENT",
        "ctaTitle": "Жаңы образга <em>даярсызбы?</em>",
        "ctaDesc": "Жаккан дизайнды тандап, жазылуу өтүнүчүн жөнөтүңүз. Калганын чогуу сүйлөшөбүз.",
        "ctaButton": "Жазылгым келет",
        "servicesHeroTag": "NAILE / THE MENU",
        "servicesHeroTitle": "Кичинекей камкордук, <em>чоң сулуулук.</em>",
        "servicesHeroDesc": "Ар кандай маанайда өзүңүздү көрсөтүүгө жардам берген кызматтар.",
        "servicesListTag": "THE SERVICES",
        "servicesListTitle": "Өзүңүзгө <em>жакканын тандаңыз.</em>",
        "servicesListDesc": "Табигый классикадан өзгөчө дизайнга чейин — көңүлүңүзгө жаккан маникюрду тандаңыз.",
        "bookService": "Кызматты тандоо",
        "filters": {
            "all": "Бардык кызматтар",
            "classic": "Маникюр",
            "coating": "Каптоо",
            "design": "Дизайн",
            "care": "Кам көрүү",
        },
        "services": [
            (
                "classic",
                "Классикалык маникюр",
                "Тыкан форма, кутикулага кам көрүү жана табигый көрүнүш.",
                650,
                45,
            ),
            (
                "classic",
                "Аралаш маникюр",
                "Тырмактын өзгөчөлүгүнө жараша кылдат иштетүү.",
                800,
                60,
            ),
            (
                "coating",
                "Маникюр + гель-лак",
                "Узак сакталган каптоо, тегиз түс жана кооз жылтырак.",
                1250,
                90,
            ),
            (
                "coating",
                "Тырмакты бекемдөө",
                "Күнүмдүк ыңгайлуулук үчүн кошумча бекемдик жана табигый форма.",
                450,
                30,
            ),
            (
                "design",
                "Френч / nail art",
                "Назик сызыктар, майда деталдар же өзгөчө дизайн.",
                350,
                30,
            ),
            (
                "care",
                "Колго SPA-кам көрүү",
                "Жумшартуу, нымдаштыруу жана жагымдуу эс алуу.",
                600,
                40,
            ),
        ],
        "faqTag": "A LITTLE MORE",
        "faqTitle": "Суроолор жана <em>жооптор.</em>",
        "faq": [
            (
                "Маникюр канча убакытка созулат?",
                "Тандалган кызматка, каптоого жана дизайнга жараша болжол менен 45–120 мүнөт.",
            ),
            (
                "Өзүмө жаккан сүрөт менен келсем болобу?",
                "Албетте! Жаккан дизайныңызды сактап, жазылганда көрсөтүңүз. Аны жасоо мүмкүнчүлүгү жана баасы "
                "өзүнчө такталат.",
            ),
            (
                "Кантип жазылсам болот?",
                "Кызматты, күндү жана убакытты тандап, даяр билдирүүнү WhatsApp аркылуу жөнөтүңүз.",
            ),
            (
                "Баасы эмнеге жараша өзгөрөт?",
                "Жыйынтык баа кызматтын түрүнө, дизайндын татаалдыгына жана кошумча каалоолоруңузга жараша "
                "болот.",
            ),
        ],
        "galleryHeroTag": "THE LOOKBOOK",
        "galleryHeroTitle": "Кийинки <em>идеяңыз.</em>",
        "galleryHeroDesc": "Назик нюд, ачык түс же жарашыктуу френч — жаңы маникюруңуз үчүн стилди тандаңыз.",
        "galleryFilter": {
            "all": "Баары",
            "nude": "Нюд",
            "french": "Френч",
            "art": "Дизайн",
            "bold": "Ачык түстөр",
        },
        "galleryItems": [
            ("nude", "Назик нюд"),
            ("french", "Жаңы френч"),
            ("bold", "Berry mood"),
            ("art", "Жумшак акцент"),
            ("french", "Назик сызыктар"),
            ("bold", "Кызыл акцент"),
            ("nude", "Natural glow"),
            ("art", "Жаркыраган деталдар"),
            ("french", "Pure elegance"),
        ],
        "lightboxHint": "Жебелер менен караңыз же Esc басыңыз",
        "aboutHeroTag": "A NOTE FROM NAILE",
        "aboutHeroTitle": "Сулуулук <em>сезимден башталат.</em>",
        "aboutHeroDesc": "Naile Studio үчүн маанилүүсү — тынч атмосфера, так деталдар жана өзүңүзгө кам көргөн "
        "жагымдуу учур.",
        "aboutTag": "OUR PHILOSOPHY",
        "aboutTitle": "Маникюрдан <em>да көбүрөөк.</em>",
        "aboutBody": "Бул жерде бир аз эс алып, иштериңизди унутуп, өзүңүзгө убакыт бөлгөнүңүздү каалайбыз. "
        "Биздин мамиле тыкан ишке, каалоолоруңузга урмат көрсөтүүгө жана эстетикага негизделет.",
        "aboutBody2": "Ар бир образдын өз мүнөзү бар. Ошондуктан биз формага, түскө жана майда деталдардын "
        "шайкештигине көңүл бурабыз. Маникюр сиздин стилиңиздин табигый бөлүгү болсун.",
        "reviewCtaTag": "YOUR STORY",
        "reviewCtaTitle": "Бизге <em>келип көрдүңүзбү?</em>",
        "reviewCtaDesc": "Келгенден кийинки таасириңиз менен бөлүшүңүз. Пикириңиз биз үчүн маанилүү.",
        "reviewCtaButton": "Пикир калтыруу",
        "reviewsTag": "KIND WORDS",
        "reviewsTitle": "Сиздин <em>жылуу сөздөрүңүз.</em>",
        "reviewsDesc": "Naile Studio кардарларынын пикирлери.",
        "reviewsLoading": "Жаңы пикирлер жүктөлүүдө…",
        "reviewsUnavailable": "Жаңы пикирлер азырынча жеткиликсиз.",
        "reviewFormTag": "AFTER YOUR VISIT",
        "reviewFormTitle": "Таасириңиз менен <em>бөлүшүңүз.</em>",
        "reviewFormDesc": "Бизден маникюр жасаттыңызбы? Кандай болгонун айтып бериңиз.",
        "reviewFormName": "Атыңыз",
        "reviewFormNamePlaceholder": "Сизге кандай кайрылсак болот",
        "reviewFormRating": "Бааңыз",
        "reviewFormRatingSuffix": "5тен",
        "reviewFormRatingPlaceholder": "Баа тандаңыз",
        "reviewFormText": "Пикириңиз",
        "reviewFormTextPlaceholder": "Эмне жакты? Эмнени жакшыртса болот?",
        "reviewFormPublish": "Пикиримди студиянын сайтына жарыялоого уруксат берем.",
        "reviewFormSubmit": "Пикир жөнөтүү",
        "reviewFormNote": "Жөнөткөндөн кийин пикириңиз «Студия жөнүндө» барагында дароо көрүнөт.",
        "reviewSubmitting": "Пикир жарыяланууда…",
        "reviewSendError": "Пикирди жарыялоо мүмкүн болгон жок. Байланышты текшерип, кайра аракет кылыңыз.",
        "reviewNameError": "Атыңызды жазыңыз (кеминде 2 белги).",
        "reviewTextError": "Пикириңиз кеминде 10 белгиден турушу керек.",
        "aboutBand": [
            ("Тактык", "Формага, каптоого жана майда деталдарга көңүл буруу."),
            ("Ыңгайлуулук", "Жагымдуу атмосфера жана тынч ритм."),
            ("Өзгөчөлүк", "Мүнөзүңүзгө шайкеш келген чечимдер."),
        ],
        "aboutDetailTag": "THE FEELING",
        "aboutDetailTitle": "Кооз. Тынч. <em>Сизче.</em>",
        "aboutDetailBody": "Назик нюд, жарашыктуу френч же ачык түс болобу — эң негизгиси, кандай сезим менен "
        "кайтканыңыз. Ал өзгөчө болушун каалайбыз.",
        "contactHeroTag": "LET’S MEET",
        "contactHeroTitle": "Сулуулук учуруңуз <em>жакында.</em>",
        "contactHeroDesc": "Кандай маникюр каалаганыңызды айтып бериңиз, жазылуунун чоо-жайын чогуу тактайбыз.",
        "contactFormTag": "REQUEST AN APPOINTMENT",
        "contactFormTitle": "Маникюрга <em>жазылуу.</em>",
        "contactFormDesc": "Кызматты, күндү жана убакытты тандаңыз — андан соң WhatsApp аркылуу дароо билдирүү жөнөтүңүз.",
        "fieldName": "Атыңыз",
        "fieldPhone": "Телефон номери",
        "fieldService": "Кызмат",
        "fieldDate": "Каалаган күн",
        "fieldTime": "Ыңгайлуу убакыт",
        "fieldComment": "Дизайн боюнча каалоо",
        "fieldPlaceholderName": "Атыңыз",
        "fieldPlaceholderPhone": "+996 700 000 000",
        "fieldPlaceholderComment": "Түс, узундук, сүрөт же башка каалоолор…",
        "fieldSelect": "Кызматты тандаңыз",
        "fieldSelectTime": "Убакытты тандаңыз",
        "fieldNote": "WhatsApp даяр билдирүү менен ачылат. Аны жөнөтсөңүз болду.",
        "submit": "Жазылуу",
        "messageTemplate": "Саламатсызбы! Менин атым {name}. {date} күнү {time} убактысына «{service}» кызматына жазылгым келет.",
        "messagePhoneLabel": "Байланыш телефону",
        "messageNoteLabel": "Дизайн боюнча каалоолорум",
        "phoneError": "Телефон номерин жазыңыз (кеминде 7 сан).",
        "contactAsideTag": "THREE SIMPLE STEPS",
        "contactAsideTitle": "Баары оңой.",
        "contactAsideDesc": "Жаккан дизайныңыздан жазылууга чейин болгону үч кадам.",
        "addressLabel": "Кызматты тандаңыз",
        "addressValue": "Маникюр, каптоо, дизайн же кам көрүү — жакканын тандаңыз.",
        "hoursLabel": "Маалыматты жазыңыз",
        "hoursValue": "Күндү, убакытты жана дизайн боюнча каалооңузду көрсөтүңүз.",
        "phoneLabel": "Өтүнүч жөнөтүңүз",
        "phoneValue": "Даяр билдирүүнү WhatsApp аркылуу жөнөтүңүз.",
        "footerTagline": "Ар бир штрихте өзүңүзгө кам көрүү.",
        "footerExplore": "Багыттар",
        "footerContact": "Байланыш",
        "footerNote": "Бир аз шыктануу",
        "footerNoteText": "Жаккан түстөрдү тандап, жаңы нерсени байкап, сулуулукту майда деталдардан табыңыз.",
        "footerBottom": "Ар бир детальга көңүл буруп жасалды",
        "footerRights": "© 2026 Naile Studio. Бардык укуктар корголгон.",
    },
    "en": {
        "language": "English",
        "nav": ["Home", "Services", "Nail inspiration", "About", "Booking"],
        "book": "Book a visit",
        "top": "Little details, a whole lot of self-love",
        "skip": "Skip to main content",
        "scroll": "Scroll to explore",
        "more": "Discover more",
        "discover": "Explore nail ideas",
        "viewAll": "All services",
        "viewGallery": "Explore the lookbook",
        "from": "from",
        "som": "KGS",
        "minutes": "min",
        "pageNotFound": "Page not found",
        "homeLabel": "Back home",
        "heroTag": "NAIL ART & SELF-CARE",
        "heroTitle": "Beauty in <em>every detail.</em>",
        "heroDesc": "A space for you, your mood and perfectly polished nails. Your little self-care ritual starts "
        "right here.",
        "heroStamp": "a little<br>me time",
        "marquee": [
            "BEAUTY IN DETAILS",
            "YOUR NAILS, YOUR STORY",
            "A LITTLE SELF-LOVE",
            "NAILE STUDIO",
        ],
        "introTag": "WELCOME TO NAILE",
        "introTitle": "Time just <em>for you.</em>",
        "introBody": "We believe true beauty is in the little things. In soft shades, delicate lines and that "
        "lovely feeling when you look at your hands and smile.",
        "introBody2": "Naile Studio is a celebration of aesthetics, thoughtful care and personal style. No rush. "
        "Just a little love in every detail.",
        "introQuote": "“A little beauty, every day — just for you.”",
        "introLink": "Our philosophy",
        "introSeal": "made with<br>love",
        "serviceTag": "OUR SIGNATURE SERVICES",
        "serviceTitle": "The art <em>of a touch.</em>",
        "serviceDesc": "From timeless classics to playful designs. Find a look that feels like you.",
        "galleryTag": "NAIL INSPIRATION",
        "galleryTitle": "A little <em>inspiration.</em>",
        "galleryDesc": "Discover your next favourite colours, shapes and little details. There is inspiration in "
        "every look.",
        "promiseTag": "WHY NAILE",
        "promiseTitle": "It’s all <em>about you.</em>",
        "promiseDesc": "We think of every little moment so your visit becomes your favourite part of the day.",
        "promises": [
            (
                "01",
                "Thoughtful details",
                "From hello to the final touch, your comfort and wishes come first.",
            ),
            (
                "02",
                "Beauty with meaning",
                "Shapes, shades and designs that make your personal style shine.",
            ),
            (
                "03",
                "A moment for you",
                "A peaceful little beauty ritual with nowhere else to be.",
            ),
        ],
        "ctaTag": "YOUR BEAUTY MOMENT",
        "ctaTitle": "Ready for <em>something new?</em>",
        "ctaDesc": "Pick the look you love and send an enquiry. We’ll take it from there together.",
        "ctaButton": "Let’s book a visit",
        "servicesHeroTag": "NAILE / THE MENU",
        "servicesHeroTitle": "Little rituals, <em>lovely results.</em>",
        "servicesHeroDesc": "Thoughtful services to complement your style, whatever your mood.",
        "servicesListTag": "THE SERVICES",
        "servicesListTitle": "Find your <em>favourite.</em>",
        "servicesListDesc": "Find a manicure to match your mood, from timeless classics to expressive designs.",
        "bookService": "Choose this service",
        "filters": {
            "all": "All services",
            "classic": "Manicure",
            "coating": "Polish",
            "design": "Nail art",
            "care": "Care",
        },
        "services": [
            (
                "classic",
                "Classic manicure",
                "Beautiful shaping, cuticle care and a clean, natural finish.",
                650,
                45,
            ),
            (
                "classic",
                "Combined manicure",
                "Precise detail work tailored to your nails.",
                800,
                60,
            ),
            (
                "coating",
                "Manicure + gel polish",
                "Long-lasting colour, a smooth finish and beautiful shine.",
                1250,
                90,
            ),
            (
                "coating",
                "Nail strengthening",
                "Extra support and a natural shape for everyday comfort.",
                450,
                30,
            ),
            (
                "design",
                "French / nail art",
                "Delicate lines, tiny details or a little creative twist.",
                350,
                30,
            ),
            (
                "care",
                "Hand SPA ritual",
                "Gentle renewal, hydration and a moment of relaxation.",
                600,
                40,
            ),
        ],
        "faqTag": "A LITTLE MORE",
        "faqTitle": "A few <em>good questions.</em>",
        "faq": [
            (
                "How long does a manicure take?",
                "Usually 45–120 minutes, depending on the service, polish and complexity of the design.",
            ),
            (
                "Can I bring inspiration photos?",
                "Of course! Save your favourite look and share it when enquiring. Feasibility and price can be "
                "discussed individually.",
            ),
            (
                "How do I request an appointment?",
                "Choose a service, date and time, then share your prepared message through WhatsApp.",
            ),
            (
                "What affects the final price?",
                "The total may depend on the chosen service, design complexity and any extra details.",
            ),
        ],
        "galleryHeroTag": "THE LOOKBOOK",
        "galleryHeroTitle": "Your next <em>inspiration.</em>",
        "galleryHeroDesc": "Subtle nude, bold colour or timeless French tips — find the look that feels like you.",
        "galleryFilter": {
            "all": "All",
            "nude": "Nude",
            "french": "French",
            "art": "Nail art",
            "bold": "Bold",
        },
        "galleryItems": [
            ("nude", "Soft nude"),
            ("french", "New French"),
            ("bold", "Berry mood"),
            ("art", "Subtle statement"),
            ("french", "Fine lines"),
            ("bold", "A touch of red"),
            ("nude", "Natural glow"),
            ("art", "Sparkle details"),
            ("french", "Pure elegance"),
        ],
        "lightboxHint": "Use arrows to browse or press Esc",
        "aboutHeroTag": "A NOTE FROM NAILE",
        "aboutHeroTitle": "Beauty starts with <em>a feeling.</em>",
        "aboutHeroDesc": "At Naile Studio, we love the simple things: a calm atmosphere, considered details and a "
        "moment devoted just to you.",
        "aboutTag": "OUR PHILOSOPHY",
        "aboutTitle": "More than <em>a manicure.</em>",
        "aboutBody": "We want this to be your space to exhale, put your to-do list aside and enjoy some time for "
        "yourself. Our approach centres on careful work, respect for your wishes and a love of "
        "aesthetics.",
        "aboutBody2": "Every look has its own character. We pay attention to the balance of shape, shade and tiny "
        "details so a manicure can feel like a natural expression of your personal style.",
        "reviewCtaTag": "YOUR STORY",
        "reviewCtaTitle": "Visited <em>our studio?</em>",
        "reviewCtaDesc": "We'd love to hear about your experience after your appointment.",
        "reviewCtaButton": "Leave a review",
        "reviewsTag": "KIND WORDS",
        "reviewsTitle": "Your <em>kind words.</em>",
        "reviewsDesc": "Reviews from Naile Studio visitors.",
        "reviewsLoading": "Loading new reviews…",
        "reviewsUnavailable": "New reviews are temporarily unavailable.",
        "reviewFormTag": "AFTER YOUR VISIT",
        "reviewFormTitle": "Share your <em>experience.</em>",
        "reviewFormDesc": "Had a manicure with us? Tell us how it went.",
        "reviewFormName": "Your name",
        "reviewFormNamePlaceholder": "How should we address you?",
        "reviewFormRating": "Rating",
        "reviewFormRatingSuffix": "out of 5",
        "reviewFormRatingPlaceholder": "Choose a rating",
        "reviewFormText": "Your review",
        "reviewFormTextPlaceholder": "What did you like? What could we improve?",
        "reviewFormPublish": "I agree to my review being published on the studio website.",
        "reviewFormSubmit": "Send review",
        "reviewFormNote": "Your review will appear on our About page as soon as it is submitted.",
        "reviewSubmitting": "Publishing review…",
        "reviewSendError": "Could not publish your review. Check your connection and try again.",
        "reviewNameError": "Please enter a name of at least 2 characters.",
        "reviewTextError": "Please write at least 10 characters.",
        "aboutBand": [
            ("Precision", "Care in every shape, finish and smallest detail."),
            ("Comfort", "A peaceful atmosphere, at a pace that feels right."),
            ("Individuality", "Choices that match the person behind the nails."),
        ],
        "aboutDetailTag": "THE FEELING",
        "aboutDetailTitle": "Beautiful. Calm. <em>So you.</em>",
        "aboutDetailBody": "Whether you love sheer nude, delicate French tips or a striking shade, it’s the "
        "feeling you leave with that matters. We want it to be special.",
        "contactHeroTag": "LET’S MEET",
        "contactHeroTitle": "Your beauty moment <em>awaits.</em>",
        "contactHeroDesc": "Tell us your dream manicure and we’ll help you with the next steps.",
        "contactFormTag": "REQUEST AN APPOINTMENT",
        "contactFormTitle": "Book your <em>beauty moment.</em>",
        "contactFormDesc": "Choose your service, date and time, then send your booking request directly through WhatsApp.",
        "fieldName": "Your name",
        "fieldPhone": "Phone number",
        "fieldService": "Service",
        "fieldDate": "Preferred date",
        "fieldTime": "Preferred time",
        "fieldComment": "Design notes",
        "fieldPlaceholderName": "Your name",
        "fieldPlaceholderPhone": "+996 700 000 000",
        "fieldPlaceholderComment": "Colours, length, a reference image or anything else…",
        "fieldSelect": "Select a service",
        "fieldSelectTime": "Choose a time",
        "fieldNote": "WhatsApp will open with your message ready. Just tap Send.",
        "submit": "Book now",
        "messageTemplate": "Hello! My name is {name}, and I'd like to book an appointment for {service} on {date} at {time}.",
        "messagePhoneLabel": "Contact number",
        "messageNoteLabel": "Design preferences",
        "phoneError": "Please enter a phone number with at least 7 digits.",
        "contactAsideTag": "THREE SIMPLE STEPS",
        "contactAsideTitle": "It’s simple.",
        "contactAsideDesc": "From a favourite look to your next appointment in three easy steps.",
        "addressLabel": "Choose your service",
        "addressValue": "Manicure, polish, nail art or care — find your favourite.",
        "hoursLabel": "Add the details",
        "hoursValue": "Pick a date and time and share your design wishes.",
        "phoneLabel": "Share your enquiry",
        "phoneValue": "Send your booking request through WhatsApp.",
        "footerTagline": "A little self-love, in every detail.",
        "footerExplore": "Explore",
        "footerContact": "Let’s talk",
        "footerNote": "A little inspiration",
        "footerNoteText": "Explore new shades, try something different and find beauty in the details.",
        "footerBottom": "Made with care for the little things",
        "footerRights": "© 2026 Naile Studio. All rights reserved.",
    },
}

PAGES = ["home", "services", "gallery", "about", "contact"]
ROUTES = {
    "home": "",
    "services": "services",
    "gallery": "gallery",
    "about": "about",
    "contact": "contact",
}
ARROW = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19 19 5M7 5h12v12"/></svg>'
DOWN = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
PLUS = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'
LEFT = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 18 9 12l6-6"/></svg>'
RIGHT = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>'
X = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>'
MENU = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7h18M3 12h18M3 17h18"/></svg>'
CLOCK = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'
PIN = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 10c0 5-8 11-8 11S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.6"/></svg>'
PHONE = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.7 19.7 0 0 1-8.6-3.1 19.4 19.4 0 0 1-6-6 19.7 19.7 0 0 1-3.1-8.7A2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7l.5 3a2 2 0 0 1-.6 1.7L7.1 10a16 16 0 0 0 6.9 6.9l1.6-1.9a2 2 0 0 1 1.7-.6l3 .5a2 2 0 0 1 1.7 1.9Z"/></svg>'


def href(locale, page, target, lang=None):
    lang = lang or locale
    source = f"{locale}/{ROUTES[page]}" if ROUTES[page] else locale
    dest = f"{lang}/{ROUTES[target]}" if ROUTES[target] else lang
    route = os.path.relpath(dest, source).replace("\\", "/")
    return "./" if route == "." else route + "/"


def assetpath(page):
    return "../assets/" if page == "home" else "../../assets/"


def picture(name, alt="", width=900, klass="", loading="lazy", extra="", source=None):
    return f'<img src="{source or img(name, width)}" alt="{escape(alt, quote=True)}" loading="{loading}" decoding="async" class="{klass}" {extra}>'


def button(url, label, cls="btn-primary"):
    return f'<a class="btn {cls}" href="{url}">{label}{ARROW}</a>'


def section_header(tag, title, desc="", extra=""):
    return f'<div class="section-intro reveal"><div><div class="eyebrow">{tag}</div><h2 class="section-title">{title}</h2></div><div><p>{desc}</p>{extra}</div></div>'


def header(t, locale, page):
    nav = "".join(
        f'<a href="{href(locale, page, p)}" class="{"active" if p == page else ""}" {"aria-current=page" if p == page else ""}>{escape(t["nav"][i])}</a>'
        for i, p in enumerate(PAGES)
    )
    langs = "".join(
        f'<a href="{href(locale, page, page, lg)}" lang="{lg}" hreflang="{lg}" class="{"current" if lg == locale else ""}" {"aria-current=true" if lg == locale else ""}>{lg.upper()}</a>'
        for lg in ["ky", "ru", "en"]
    )
    mobnav = "".join(
        f'<a href="{href(locale, page, p)}" class="{"active" if p == page else ""}">{escape(t["nav"][i])}{ARROW}</a>'
        for i, p in enumerate(PAGES)
    )
    moblang = "".join(
        f'<a href="{href(locale, page, page, lg)}" class="{"current" if lg == locale else ""}">{lg.upper()}</a>'
        for lg in ["ky", "ru", "en"]
    )
    return f'''<a class="skip-link" href="#main">{t["skip"]}</a><div class="topnote"><span>✳</span>{t["top"]}<span>✳</span></div>
 <header class="header" id="header"><div class="container header-inner"><a class="brand" href="{href(locale, page, "home")}" aria-label="Naile Studio — {t["nav"][0]}"><span class="brand-mark">n</span><span class="brand-word">naile<small>STUDIO</small></span></a>
 <nav class="nav" aria-label="Main navigation">{nav}</nav><div class="header-actions"><div class="languages" aria-label="Language">{langs}</div>{button(href(locale, page, "contact"), t["book"], "btn-primary header-book")}<button class="mobile-menu-btn" id="mobile-toggle" type="button" aria-controls="mobile-panel" aria-label="Menu" aria-expanded="false">{MENU}</button></div></div></header>
 <div class="mobile-panel" id="mobile-panel" inert><nav class="mobile-nav" aria-label="Mobile navigation">{mobnav}</nav><div class="mobile-langs">{moblang}</div></div>'''


def footer(t, locale, page):
    nav = "".join(
        f'<a href="{href(locale, page, p)}">{escape(t["nav"][i])}</a>'
        for i, p in enumerate(PAGES)
    )
    return f'''<footer class="footer"><div class="container"><div class="footer-grid"><div><a class="brand" href="{href(locale, page, "home")}"><span class="brand-mark">n</span><span class="brand-word">naile<small>STUDIO</small></span></a><p class="footer-desc">{t["footerTagline"]}</p><div class="eyebrow gold">NAIL ART & SELF-CARE</div></div><div class="footer-col"><h4>{t["footerExplore"]}</h4>{nav}</div><div class="footer-col"><h4>{t["footerContact"]}</h4><a href="{href(locale, page, "contact")}">{t["book"]} {ARROW}</a><a href="{href(locale, page, "gallery")}">{t["viewGallery"]}</a></div><div class="footer-col"><h4>{t["footerNote"]}</h4><p>{t["footerNoteText"]}</p></div></div><div class="footer-bottom"><span>{t["footerRights"]}</span><span>{t["footerBottom"]}</span><button class="back-top" type="button" data-scroll-top aria-label="Back to top"><svg class="icon" viewBox="0 0 24 24"><path d="m6 14 6-6 6 6"/></svg></button></div></div></footer>'''


def cta(t, locale, page):
    return f"""<section class="cta-panel"><div class="container cta-content reveal"><div class="eyebrow light">{t["ctaTag"]}</div><h2>{t["ctaTitle"]}</h2><p>{t["ctaDesc"]}</p>{button(href(locale, page, "contact"), t["ctaButton"], "btn-light")}</div></section>"""


def home(t, locale):
    service_imgs = ["nude", "french", "red"]
    cards = "".join(
        f'''<a class="service-card reveal" href="{href(locale, "home", "services")}"><div class="service-visual">{picture(im, t["services"][index][1], 720)}<span class="service-bubble">0{index + 1} /</span></div><div class="service-info"><div><h3>{t["services"][index][1]}</h3><p>{t["from"]} {t["services"][index][3]} {t["som"]}</p></div><span class="service-arrow">{ARROW}</span></div></a>'''
        for index, im in zip([0, 2, 4], service_imgs)
    )
    strips = [("rose", 3), ("french", 1), ("red", 5), ("sparkle", 7)]
    works = "".join(
        f'''<a href="{href(locale, "home", "gallery")}" aria-label="{t["galleryItems"][i][1]}">{picture(im, t["galleryItems"][i][1], 680)}<span class="gallery-strip-label">{t["galleryItems"][i][1]}</span></a>'''
        for im, i in strips
    )
    promises = "".join(
        f'<div class="promise-item reveal"><div class="promise-num">{num} /</div><h3>{title}</h3><p>{desc}</p></div>'
        for num, title, desc in t["promises"]
    )
    marquee = "".join(f"<span>✳</span>{escape(s)}" for s in t["marquee"])
    return f'''<section class="hero"><div class="hero-copy"><div class="eyebrow">{t["heroTag"]}</div><h1 class="display">{t["heroTitle"]}</h1><p class="hero-desc">{t["heroDesc"]}</p><div class="hero-actions">{button(href(locale, "home", "contact"), t["book"])}<a class="text-link" href="{href(locale, "home", "gallery")}">{t["discover"]}{ARROW}</a></div><div class="hero-scroll">{t["scroll"]}</div></div><div class="hero-photo">{picture("hero", t["heroDesc"], 1500, loading="eager", extra='fetchpriority="high"', source=HOME_HERO_IMAGE)}<div class="hero-stamp">{t["heroStamp"]}</div></div></section>
 <div class="marquee" aria-hidden="true">{marquee}<span>✳</span></div>
 <section class="section-pad"><div class="container intro-grid"><div class="intro-photos reveal">{picture("hands", "Manicure in progress", 950, "intro-large")}{picture("polish", "Nail studio nail polish", 400, "intro-small")}<div class="intro-seal">{t["introSeal"]}</div></div><div class="intro-copy reveal"><div class="eyebrow">{t["introTag"]}</div><h2 class="section-title">{t["introTitle"]}</h2><p class="body-copy">{t["introBody"]}</p><p class="body-copy">{t["introBody2"]}</p><div class="divider-line"></div><div class="intro-quote">{t["introQuote"]}</div><a class="text-link" href="{href(locale, "home", "about")}">{t["introLink"]}{ARROW}</a></div></div></section>
 <section class="section-pad service-preview"><div class="container">{section_header(t["serviceTag"], t["serviceTitle"], t["serviceDesc"])}<div class="service-cards">{cards}</div><div class="gallery-more">{button(href(locale, "home", "services"), t["viewAll"], "btn-outline")}</div></div></section>
 <section class="section-pad"><div class="container">{section_header(t["galleryTag"], t["galleryTitle"], t["galleryDesc"])}<div class="gallery-strip reveal">{works}</div><div class="gallery-more">{button(href(locale, "home", "gallery"), t["viewGallery"], "btn-outline")}</div></div></section>
 <section class="section-pad promise"><div class="container">{section_header(t["promiseTag"], t["promiseTitle"], t["promiseDesc"])}<div class="promise-row">{promises}</div></div></section>{cta(t, locale, "home")}'''


def subhero(t, locale, page, tag, title, desc, photo=None):
    crumb = f'<div class="breadcrumb"><a href="{href(locale, page, "home")}">{t["nav"][0]}</a><span>/</span>{t["nav"][PAGES.index(page)]}</div>'
    content = f'<div class="page-hero-content">{crumb}<div class="eyebrow" style="margin-top:38px">{tag}</div><h1 class="display">{title}</h1><p class="lead">{desc}</p></div>'
    if photo:
        return f'<section class="page-hero split">{content}<div class="page-hero-image">{picture(photo, desc, 1400, loading="eager")}</div></section>'
    return (
        f'<section class="page-hero"><div class="container">{content}</div></section>'
    )


def services(t, locale):
    filters = "".join(
        f'<button type="button" class="filter-btn" data-filter="{k}" aria-pressed="{str(k == "all").lower()}">{v}</button>'
        for k, v in t["filters"].items()
    )
    cards = ""
    for i, (cat, name, desc, price, duration) in enumerate(t["services"]):
        cards += f'''<article class="price-card reveal" data-category="{cat}"><div><div class="price-cat">{t["filters"][cat]}</div><h3>{name}</h3><p>{desc}</p><div class="price-meta"><span>{CLOCK} {duration} {t["minutes"]}</span></div><a class="book-inline" href="{href(locale, "services", "contact")}?service={i}">{t["bookService"]} ↗</a></div><div class="price-money">{t["from"]} {price}<span>{t["som"]}</span></div></article>'''
    faq = "".join(
        f"""<div class="faq-item"><button type="button" class="faq-q" aria-expanded="false">{question}{PLUS}</button><div class="faq-a"><div class="faq-a-inner"><p>{answer}</p></div></div></div>"""
        for question, answer in t["faq"]
    )
    return (
        subhero(
            t,
            locale,
            "services",
            t["servicesHeroTag"],
            t["servicesHeroTitle"],
            t["servicesHeroDesc"],
            "nude",
        )
        + f"""<section class="section-pad"><div class="container">{section_header(t["servicesListTag"], t["servicesListTitle"], t["servicesListDesc"])}<div class="filter-row" data-filter-group="category">{filters}</div><div class="service-list">{cards}</div></div></section><section class="section-pad service-preview"><div class="container"><div class="eyebrow" style="text-align:center">{t["faqTag"]}</div><h2 class="section-title" style="text-align:center;margin-bottom:38px">{t["faqTitle"]}</h2><div class="faq">{faq}</div></div></section>"""
        + cta(t, locale, "services")
    )


GALLERY_PHOTOS = [
    "nude",
    "french",
    "hero",
    "rose",
    "french2",
    "red",
    "nude",
    "sparkle",
    "french2",
]


def gallery(t, locale):
    filters = "".join(
        f'<button type="button" class="filter-btn" data-filter="{k}" aria-pressed="{str(k == "all").lower()}">{v}</button>'
        for k, v in t["galleryFilter"].items()
    )
    works = ""
    for i, ((cat, name), photo) in enumerate(zip(t["galleryItems"], GALLERY_PHOTOS)):
        works += f'''<button type="button" class="work-card reveal" data-category="{cat}" data-lightbox="{i}" data-photo="{img(photo, 1600)}" data-caption="{escape(name, quote=True)}" aria-label="{escape(name, quote=True)} — zoom">{picture(photo, name, 850)}<span class="work-caption"><span><strong>{name}</strong><small>{t["galleryFilter"][cat]}</small></span>{ARROW}</span></button>'''
    return (
        subhero(
            t,
            locale,
            "gallery",
            t["galleryHeroTag"],
            t["galleryHeroTitle"],
            t["galleryHeroDesc"],
        )
        + f"""<section class="section-pad"><div class="container"><div class="filter-row" data-filter-group="gallery">{filters}</div><div class="masonry-gallery">{works}</div></div></section><div class="lightbox" role="dialog" aria-modal="true" aria-label="Gallery" id="lightbox"><button class="lightbox-close" aria-label="Close">{X}</button><button class="lightbox-arrow prev" aria-label="Previous">{LEFT}</button><img src="" alt=""><div class="lightbox-caption"></div><button class="lightbox-arrow next" aria-label="Next">{RIGHT}</button></div>"""
        + cta(t, locale, "gallery")
    )


def reviews_section(t, locale):
    examples = json.loads((ROOT / "assets/data/reviews.json").read_text("utf-8"))
    sample_cards = "".join(
        '<blockquote class="review-card reveal">'
        f'<span class="review-index">{index:02d} /</span>'
        f"<p>{escape(item[locale])}</p>"
        "</blockquote>"
        for index, item in enumerate(examples, start=1)
    )
    return (
        '<section class="section-pad reviews-section" id="reviews">'
        '<div class="container">'
        f"{section_header(t['reviewsTag'], t['reviewsTitle'], t['reviewsDesc'])}"
        f'<div class="review-grid" id="live-reviews" aria-live="polite" data-rating-suffix="{escape(t["reviewFormRatingSuffix"], quote=True)}"></div>'
        f'<p class="reviews-status" id="reviews-status" role="status" data-loading="{escape(t["reviewsLoading"], quote=True)}" data-error="{escape(t["reviewsUnavailable"], quote=True)}">{escape(t["reviewsLoading"])}</p>'
        f'<div class="review-grid sample-reviews">{sample_cards}</div>'
        '<div class="review-invitation-content">'
        f'<h3 class="review-invitation-title">{t["reviewCtaTitle"]}</h3>'
        f'<p class="body-copy">{t["reviewCtaDesc"]}</p>'
        f"{button(href(locale, 'about', 'contact') + '#leave-review', t['reviewCtaButton'])}"
        "</div></div></section>"
    )


def about(t, locale):
    bands = "".join(
        f'<div class="reveal"><h3>{title}</h3><p>{desc}</p></div>'
        for title, desc in t["aboutBand"]
    )
    return (
        subhero(
            t,
            locale,
            "about",
            t["aboutHeroTag"],
            t["aboutHeroTitle"],
            t["aboutHeroDesc"],
            "interior",
        )
        + f"""<section class="section-pad"><div class="container about-story"><div class="reveal">{picture("hands", "Manicure close up", 1050, "about-story-photo")}</div><div class="reveal"><div class="eyebrow">{t["aboutTag"]}</div><h2 class="section-title">{t["aboutTitle"]}</h2><p class="body-copy">{t["aboutBody"]}</p><p class="body-copy">{t["aboutBody2"]}</p><div class="divider-line"></div>{button(href(locale, "about", "contact"), t["book"])}</div></div></section>"""
        + reviews_section(t, locale)
        + f'''<section class="section-pad service-preview"><div class="container"><div class="feature-band">{bands}</div><div class="about-story" style="margin-top:90px"><div class="reveal"><div class="eyebrow">{t["aboutDetailTag"]}</div><h2 class="section-title">{t["aboutDetailTitle"]}</h2><p class="body-copy">{t["aboutDetailBody"]}</p><a class="text-link" href="{href(locale, "about", "gallery")}">{t["viewGallery"]}{ARROW}</a></div><div class="reveal"><div class="about-photo-grid">{picture("rose", "Soft pink manicure", 800)}{picture("polish", "Nail polish bottles", 640)}</div></div></div></div></section>'''
        + cta(t, locale, "about")
    )


def review_form_section(t, locale):
    stars = "".join(
        (
            f'<label class="review-star-option">'
            f'<input type="radio" name="rating" value="{rating}" required>'
            f'<span class="review-star" aria-hidden="true">★</span>'
            f'<span class="visually-hidden">{rating} {escape(t["reviewFormRatingSuffix"])}</span>'
            "</label>"
        )
        for rating in range(1, 6)
    )
    return (
        '<section class="section-pad review-form-section" id="leave-review">'
        '<div class="container review-form-layout">'
        '<div class="review-form-intro reveal">'
        f'<div class="eyebrow">{t["reviewFormTag"]}</div>'
        f'<h2 class="section-title">{t["reviewFormTitle"]}</h2>'
        f'<p class="body-copy">{t["reviewFormDesc"]}</p>'
        "</div>"
        '<div class="booking-panel reveal">'
        f'<form id="review-form" data-success-url="{href(locale, "contact", "about")}#reviews">'
        '<div class="field">'
        f'<label for="review-name">{t["reviewFormName"]} *</label>'
        f'<input id="review-name" name="name" type="text" required minlength="2" maxlength="80" autocomplete="name" placeholder="{escape(t["reviewFormNamePlaceholder"], quote=True)}">'
        "</div>"
        '<fieldset class="review-rating-field">'
        f"<legend>{t['reviewFormRating']} *</legend>"
        '<div class="review-rating-control">'
        f'<div class="review-stars">{stars}</div>'
        f'<output class="review-rating-value" id="review-rating-value" aria-live="polite" data-suffix="{escape(t["reviewFormRatingSuffix"], quote=True)}" data-placeholder="{escape(t["reviewFormRatingPlaceholder"], quote=True)}">{escape(t["reviewFormRatingPlaceholder"])}</output>'
        "</div>"
        "</fieldset>"
        '<div class="field">'
        f'<label for="review-text">{t["reviewFormText"]} *</label>'
        f'<textarea id="review-text" name="review" required minlength="10" maxlength="1000" rows="5" placeholder="{escape(t["reviewFormTextPlaceholder"], quote=True)}"></textarea>'
        "</div>"
        '<label class="review-consent">'
        '<input type="checkbox" name="publish" value="yes" required>'
        f"<span>{t['reviewFormPublish']}</span>"
        "</label>"
        '<label class="review-honeypot" aria-hidden="true">'
        'Website <input type="text" name="website" tabindex="-1" autocomplete="off">'
        "</label>"
        '<div class="form-actions">'
        f'<button type="submit" class="btn btn-primary">{t["reviewFormSubmit"]}{ARROW}</button>'
        f'<p class="form-note">{t["reviewFormNote"]}</p>'
        '<p class="review-form-status" id="review-form-status" role="status" aria-live="polite"></p>'
        "</div>"
        "</form></div></div></section>"
    )


def contact(t, locale):
    opts = "".join(
        f'<option value="{i}">{escape(row[1])}</option>'
        for i, row in enumerate(t["services"])
    )
    times = "".join(
        f"<option>{hh:02d}:{mm:02d}</option>" for hh in range(9, 21) for mm in (0, 30)
    )
    return (
        subhero(
            t,
            locale,
            "contact",
            t["contactHeroTag"],
            t["contactHeroTitle"],
            t["contactHeroDesc"],
        )
        + f'''<section class="section-pad"><div class="container contact-layout"><div class="booking-panel reveal"><div class="eyebrow">{t["contactFormTag"]}</div><h2>{t["contactFormTitle"]}</h2><p>{t["contactFormDesc"]}</p><form id="booking-form" novalidate><div class="form-grid"><div class="field"><label for="name">{t["fieldName"]} *</label><input id="name" name="name" required minlength="2" maxlength="80" autocomplete="name" placeholder="{t["fieldPlaceholderName"]}"></div><div class="field"><label for="phone">{t["fieldPhone"]} *</label><input id="phone" type="tel" name="phone" required minlength="7" maxlength="30" inputmode="tel" autocomplete="tel" placeholder="{t["fieldPlaceholderPhone"]}"></div><div class="field full"><label for="service">{t["fieldService"]} *</label><select id="service" name="service" required><option value="">{t["fieldSelect"]}</option>{opts}</select></div><div class="field"><label for="date">{t["fieldDate"]} *</label><input id="date" name="date" type="date" required></div><div class="field"><label for="time">{t["fieldTime"]} *</label><select id="time" name="time" required><option value="">{t["fieldSelectTime"]}</option>{times}</select></div><div class="field full"><label for="comment">{t["fieldComment"]}</label><textarea id="comment" name="comment" maxlength="800" placeholder="{t["fieldPlaceholderComment"]}"></textarea></div></div><div class="form-actions"><button class="btn btn-primary" type="submit">{t["submit"]}{ARROW}</button><p class="form-note">{t["fieldNote"]}</p></div></form></div><aside class="contact-aside reveal"><div class="eyebrow">{t["contactAsideTag"]}</div><h3>{t["contactAsideTitle"]}</h3><p>{t["contactAsideDesc"]}</p><div class="contact-points"><div class="contact-point"><span class="step-number" aria-hidden="true">01</span><div><strong>{t["addressLabel"]}</strong><span>{t["addressValue"]}</span></div></div><div class="contact-point"><span class="step-number" aria-hidden="true">02</span><div><strong>{t["hoursLabel"]}</strong><span>{t["hoursValue"]}</span></div></div><div class="contact-point"><span class="step-number" aria-hidden="true">03</span><div><strong>{t["phoneLabel"]}</strong><span>{t["phoneValue"]}</span></div></div></div>{picture("interior", "Aesthetic nail salon", 850, "contact-image")}</aside></div></section>'''
        + review_form_section(t, locale)
    )


def render(locale, page):
    t = TRANSLATIONS[locale]
    content = {
        "home": home,
        "services": services,
        "gallery": gallery,
        "about": about,
        "contact": contact,
    }[page](t, locale)
    paths = assetpath(page)
    descriptions = {
        "home": t["heroDesc"],
        "services": t["servicesHeroDesc"],
        "gallery": t["galleryHeroDesc"],
        "about": t["aboutHeroDesc"],
        "contact": t["contactHeroDesc"],
    }
    title = (
        "Naile Studio"
        if page == "home"
        else f"{t['nav'][PAGES.index(page)]} — Naile Studio"
    )
    social = img("nude", 1200)
    alternates = "".join(
        f'<link rel="alternate" hreflang="{lng}" href="{href(locale, page, page, lng)}">'
        for lng in ["ky", "ru", "en"]
    )
    page_data = {
        "messageTemplate": t["messageTemplate"],
        "messagePhoneLabel": t["messagePhoneLabel"],
        "messageNoteLabel": t["messageNoteLabel"],
        "phoneError": t["phoneError"],
        "serviceNames": [x[1] for x in t["services"]],
    }
    if page == "contact":
        page_data.update(
            {
                "reviewNameError": t["reviewNameError"],
                "reviewTextError": t["reviewTextError"],
                "reviewSendError": t["reviewSendError"],
                "reviewSubmitting": t["reviewSubmitting"],
            }
        )
    json_t = json.dumps(page_data, ensure_ascii=False).replace("</", "<\\/")
    mobile_cta = (
        ""
        if page == "contact"
        else f'<a class="mobile-booking" href="{href(locale, page, "contact")}"><span>{t["book"]}</span>{ARROW}</a>'
    )
    html = f'''<!doctype html><html lang="{locale}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#faf6f1"><meta name="color-scheme" content="light"><meta name="description" content="{escape(descriptions[page], quote=True)}"><meta property="og:title" content="{escape(title, quote=True)}"><meta property="og:type" content="website"><meta property="og:description" content="{escape(descriptions[page], quote=True)}"><meta property="og:image" content="{social}">{alternates}<title>{escape(title)}</title><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preconnect" href="https://images.unsplash.com"><link rel="stylesheet" href="{paths}css/style.css"><link rel="icon" href="{paths}favicon.svg" type="image/svg+xml"><script src="{paths}js/config.js" defer></script><script src="{paths}js/main.js" defer></script><script type="application/json" id="page-translations">{json_t}</script></head><body data-lang="{locale}" data-page="{page}">{header(t, locale, page)}<main id="main">{content}</main>{mobile_cta}{footer(t, locale, page)}</body></html>'''
    target = ROOT / locale / (ROUTES[page] or "") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html, encoding="utf-8")
    return target


if __name__ == "__main__":
    # Run scripts/format.sh after regeneration to format the generated HTML.
    paths = [render(locale, page) for locale in ["ky", "ru", "en"] for page in PAGES]
    root_index = """<!doctype html>
<html lang="en">
    <head>
        <meta charset="utf-8" />
        <meta name="viewport" content="width=device-width,initial-scale=1" />
        <title>Naile Studio</title>
        <meta http-equiv="refresh" content="0;url=ru/" />
        <script>
            location.replace("ru/");
        </script>
    </head>
    <body>
        <a href="ru/">Naile Studio — Русский</a>
    </body>
</html>
"""
    (ROOT / "index.html").write_text(root_index, encoding="utf-8")
    print(
        "Generated",
        len(paths),
        "localized pages:",
        *[str(x.relative_to(ROOT)) for x in paths],
        sep="\n - ",
    )
