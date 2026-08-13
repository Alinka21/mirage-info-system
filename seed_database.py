from app import app
from models import db, Category, Floor, Organization, Banner, News
from datetime import date

with app.app_context():
     # Очищаем старые данные, чтобы избежать конфликтов и KeyError
    db.drop_all()
    db.create_all()

    categories_list = [
        "Одежда",
        "Продукты",
        "Для дома",
        "Здоровье",
        "Красота",
        "Спорт",
        "Развлечения",
        "Ювелирные изделия",
        "Кафе",
        "Электроника",
        "Другое"
    ]
    
    cat_dict = {}
    for name in categories_list:
        cat = Category.query.filter_by(name=name).first()
        if not cat:
            cat = Category(name=name)
            db.session.add(cat)
            db.session.commit()
        cat_dict[name] = cat



    floor_dict = {}
    for f_num in [1, 2, 3]:
        floor = Floor.query.filter_by(number=f_num).first()
        if not floor:
            floor = Floor(number=f_num)
            db.session.add(floor)
            db.session.commit()
        floor_dict[f_num] = floor


    organizations = [
        # --- 1 ЭТАЖ ---
        Organization(
            name="Айкрафт Оптика",
            description="Федеральная сеть салонов оптики. Мужские, женские и детские очки, контактные линзы и бесплатная проверка зрения.",
            room="101", working_hours="09:00-21:00", phone="+7 (8464) 99-00-11",
            image="eyecraft.jpg",
            logo="eyecraft.logo.png",
            category_id=cat_dict["Здоровье"].id,
            floor_id=floor_dict[1].id
        ),
        Organization(
            name="Радуга продуктов",
            description="Продуктовый супермаркет. Всегда свежие овощи, фрукты, мясо, молочная продукция и горячая выпечка.",
            room="102", working_hours="08:00-22:00", phone="+7 (8464) 99-00-12",
            image="radugamaxi.jpg",
            logo="radugamaxi.logo.png",
            category_id=cat_dict["Продукты"].id,
            floor_id=floor_dict[1].id
        ),
        Organization(
            name="Стройбастэр",
            description="Магазин строительных и отделочных материалов. Инструменты, сантехника, крепеж, обои и краски.",
            room="103", working_hours="09:00-20:00", phone="+7 (8464) 99-00-13",
            image="stroybaster.jpg",
            logo="stroybaster.logo.png",
            category_id=cat_dict["Для дома"].id,
            floor_id=floor_dict[1].id
        ),
        Organization(
            name="Городской аптечный склад",
            description="Широкий выбор лекарственных средств, витаминов, медицинской техники и уходовой косметики.",
            room="104", working_hours="09:00-21:00", phone="+7 (8464) 99-00-14",
            image="pharmacy.jpg",
            logo="pharmacy.logo.png",
            category_id=cat_dict["Здоровье"].id,
            floor_id=floor_dict[1].id
        ),
        Organization(
            name="RBT.ru",
            description="Гипермаркет бытовой техники и электроники. Смартфоны, ноутбуки, телевизоры и кухонные приборы.",
            room="105", working_hours="10:00-21:00", phone="+7 (8464) 99-00-15",
            image="rbt.jpg",
            logo="rbt.logo.png",
            category_id=cat_dict["Электроника"].id,
            floor_id=floor_dict[1].id
        ),
        Organization(
            name="Aurora Home",
            description="Салон мебели для дома и сада",
            room="205", working_hours="10:00-20:00", phone="+7 (8464) 00-00-05",
            image="aurora.jpg",
            logo="aurora.logo.png",
            category_id=cat_dict["Для дома"].id,
            floor_id=floor_dict[1].id
        ),

        # --- 2 ЭТАЖ ---
        Organization(
            name="Фелиция",
            description="Салон нижнего белья и трикотажа. Высокое качество, изысканный стиль и комфорт на каждый день.",
            room="106", working_hours="10:00-20:00", phone="+7 (8464) 99-00-16",
            image="Felicia.jpg",
            logo="Felicia.logo.png",
            category_id=cat_dict["Одежда"].id,
            floor_id=floor_dict[2].id
        ),
        Organization(
            name="Pandora",
            description="Фирменный магазин женской одежды",
            room="107", working_hours="10:00-21:00", phone="+7 (8464) 99-00-17",
            image="pandora.jpg",
            logo="pandora.logo.png",
            category_id=cat_dict["Одежда"].id,
            floor_id=floor_dict[2].id
        ),
        Organization(
            name="Детский центр 'Сказочный город'",
            description="Огромная развлекательная зона для детей. Игровые лабиринты, батутный комплекс, аниматоры и проведение дней рождения.",
            room="202", working_hours="10:00-21:00", phone="+7 (8464) 00-00-02",
            image="kids.jpg",
            logo="kids.logo.png",
            category_id=cat_dict["Развлечения"].id,
            floor_id=floor_dict[2].id
        ),
        Organization(
            name="ELVIS",
            description="Магазин стильной мужской одежды. Деловые костюмы, повседневный casual, куртки и аксессуары.",
            room="203", working_hours="10:00-20:00", phone="+7 (8464) 00-00-03",
            image="elvis.jpg",
            logo="elvis.logo.png",
            category_id=cat_dict["Одежда"].id,
            floor_id=floor_dict[2].id
        ),
        Organization(
            name="Egoist",
            description="Бутик мужской одежды. Эксклюзивные коллекции и трендовые новинки.",
            room="204", working_hours="10:00-20:00", phone="+7 (8464) 00-00-04",
            image="egoist.jpg",
            logo="egoist.logo.png",
            category_id=cat_dict["Одежда"].id,
            floor_id=floor_dict[2].id
        ),

        # --- 3 ЭТАЖ ---
        Organization(
            name="Quartz Fitness Club",
            description="Премиальный фитнес-клуб Сызрани. Современный тренажерный зал, кардиозона и йога.",
            room="301", working_hours="07:00-23:00", phone="+7 (8464) 33-44-55",
            image="quartz.jpg",
            logo="quartz.logo.png",
            category_id=cat_dict["Спорт"].id,
            floor_id=floor_dict[3].id
        ),
        Organization(
            name="Папа Мираджио",
            description="Уютное семейное кафе на фуд-корте. Итальянская пицца на тонком тесте, паста и десерты.",
            room="302", working_hours="10:00-22:00", phone="+7 (8464) 77-88-99",
            image="papa miraggio.jpg",
            logo="papa miraggio.logo.png",
            category_id=cat_dict["Кафе"].id,
            floor_id=floor_dict[3].id
        ),
        Organization(
            name="Кинотеатр Q-Cinema",
            description="Современный многозальный кинотеатр в ТЦ Мираж. Громкие мировые премьеры и удобные кресла.",
            room="201", working_hours="10:00-23:00", phone="+7 (8464) 00-00-01",
            image="qcinema.jpg",
            logo="qcinema.logo.png",
            category_id=cat_dict["Развлечения"].id,
            floor_id=floor_dict[3].id
        ),
        Organization(
            name="МедКосмоКлиник",
            description="Центр современной косметологии и медицины. Профессиональный уход за кожей и лазерные технологии.",
            room="303", working_hours="09:00-20:00", phone="+7 (8464) 55-66-77",
            image="medcosmoclinic.jpg",
            logo="medcosmoclinic.logo.png",
            category_id=cat_dict["Красота"].id,
            floor_id=floor_dict[3].id
        ),
        Organization(
            name="Солнечный рай",
            description="Студия загара и фито-бар. Идеальный загар в любое время года и полезные коктейли.",
            room="304", working_hours="10:00-21:00", phone="+7 (8464) 11-22-33",
            image="sunrise.jpg",
            logo="sunrise.logo.png",
            category_id=cat_dict["Красота"].id,
            floor_id=floor_dict[3].id
        )
    ]

    # Добавляем организации в БД с проверкой на дубликаты
    for org in organizations:
        exists = Organization.query.filter_by(name=org.name).first()
        if not exists:
            db.session.add(org)
    
    db.session.commit()
    print("Все организации успешно добавлены в базу!")

    # 4. Добавление баннеров для главной страницы
    banners = [
        Banner(title="ТЦ Мираж", subtitle="Добро пожаловать в наш торговый центр!", image="1.jpg"),
        Banner(title="Кинотеатр Q-Cinema", subtitle="Смотрите новинки кино у нас!", image="2.jpg")
    ]
    for b in banners:
        if not Banner.query.filter_by(title=b.title).first():
            db.session.add(b)
            
    # 5. Добавление новостей
    news_list = [
        News(title="Открытие нового магазина", short_description="У нас открылся новый магазин одежды!", content="Полное описание...", image="egoist.jpg", created_at=date(2026, 8, 1)),
        News(title="Расписание Q-Cinema", short_description="Новое расписание сеансов уже на сайте!", content="Полное описание...", image="qcinema.jpg", created_at=date(2026, 8, 1))
    ]
    for n in news_list:
        if not News.query.filter_by(title=n.title).first():
            db.session.add(n)

    db.session.commit()
    print("Тестовые данные (баннеры и новости) успешно обновлены!")
