from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Category(db.Model):
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)

    organizations = db.relationship(
        "Organization",
        backref="category",
        lazy=True
    )


class Floor(db.Model):
    __tablename__ = "floors"

    id = db.Column(db.Integer, primary_key=True)
    number = db.Column(db.Integer, nullable=False)
    image = db.Column(db.String(255))

    organizations = db.relationship(
        "Organization",
        backref="floor",
        lazy=True
    )


class Organization(db.Model):
    __tablename__ = "organizations"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(150), nullable=False)

    description = db.Column(db.Text)

    room = db.Column(db.String(20))

    working_hours = db.Column(db.String(100))

    phone = db.Column(db.String(30))

    image = db.Column(db.String(255))

    logo = db.Column(db.String(255))

    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.id"),
        nullable=False
    )

    floor_id = db.Column(
        db.Integer,
        db.ForeignKey("floors.id"),
        nullable=False
    )

    website = db.Column(
    db.String(255),
    nullable=True
    )

class News(db.Model):

    __tablename__ = "news"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200),
        nullable=False
    )

    image = db.Column(
        db.String(255)
    )

    short_description = db.Column(
        db.Text
    )

    content = db.Column(
        db.Text
    )

    created_at = db.Column(
        db.Date,
        nullable=False
    )

    def __repr__(self):

        return f"<News {self.title}>"

class Contact(db.Model):

    __tablename__ = "contacts"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    address = db.Column(
        db.String(255),
        nullable=False
    )

    phone = db.Column(
        db.String(50),
        nullable=False
    )

    email = db.Column(
        db.String(120),
        nullable=False
    )

    working_hours = db.Column(
        db.String(100),
        nullable=False
    )

    vk = db.Column(db.String(255))

    telegram = db.Column(db.String(255))

class Subscriber(db.Model):
    __tablename__ = "subscribers"

    id = db.Column(db.Integer, primary_key=True)

    email = db.Column(
        db.String(255),
        unique=True,
        nullable=False
    )


class MapObject(db.Model):
    __tablename__ = "map_objects"

    id = db.Column(db.Integer, primary_key=True)

    x = db.Column(db.Integer)

    y = db.Column(db.Integer)

    floor_id = db.Column(
        db.Integer,
        db.ForeignKey("floors.id")
    )

    organization_id = db.Column(
        db.Integer,
        db.ForeignKey("organizations.id")
    )

    organization = db.relationship(
    "Organization"
    )

class Banner(db.Model):

    __tablename__ = "banners"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    title = db.Column(
        db.String(200),
        nullable=False
    )

    subtitle = db.Column(
        db.String(300)
    )

    image = db.Column(
        db.String(255),
        nullable=False
    )

    is_active = db.Column(
        db.Boolean,
        default=True
    )