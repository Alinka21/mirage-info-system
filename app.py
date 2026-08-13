from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session
)

import os
import re

from config import Config
from models import (
    db,
    Organization,
    Category,
    Floor,
    News,
    Contact,
    Subscriber
)

from functools import wraps

from datetime import datetime

EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)


def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get("admin"):
            return redirect(url_for("admin_login"))
        return f(*args, **kwargs)
    return decorated


@app.route("/")
def index():

    latest_news = News.query.order_by(
        News.created_at.desc()
    ).limit(3).all()

    organizations = Organization.query.limit(6).all()

    return render_template(
        "index.html",
        latest_news=latest_news,
        organizations=organizations
    )

@app.route("/shops")
def shops():

    search = request.args.get("search", "")

    category_id = request.args.get("category", type=int)

    query = Organization.query

    if search:

        query = query.filter(
            Organization.name.contains(search)
        )

    if category_id:

        query = query.filter_by(
            category_id=category_id
        )

    organizations = query.order_by(
        Organization.name
    ).all()

    categories = Category.query.order_by(
        Category.name
    ).all()

    return render_template(

        "shops.html",

        organizations=organizations,

        categories=categories,

        search=search,

        selected_category=category_id

    )

@app.route("/shops/<int:organization_id>")
def shop_details(organization_id):

    organization = Organization.query.get_or_404(
        organization_id
    )

    return render_template(
        "shop_details.html",
        organization=organization
    )

@app.route("/news")
def news():

    news_list = News.query.order_by(
        News.created_at.desc()
    ).all()

    return render_template(
        "news.html",
        news_list=news_list
    )

@app.route("/news/<int:news_id>")
def news_detail(news_id):

    news_item = News.query.get_or_404(news_id)

    return render_template(
        "news_detail.html",
        news=news_item
    )


@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        login = request.form["login"]

        password = request.form["password"]

        if (
            login == app.config["ADMIN_LOGIN"]
            and
            password == app.config["ADMIN_PASSWORD"]
        ):

            session["admin"] = True

            return redirect(url_for("admin_panel"))

        return render_template(
            "admin/login.html",
            error="Неверный логин или пароль."
        )

    return render_template("admin/login.html")


@app.route("/admin/logout")
def admin_logout():
    session.pop("admin", None)
    return redirect(url_for("admin_login"))


@app.route("/admin")
@login_required
def admin_panel():
    return render_template("admin/panel.html")


@app.route("/admin/organizations")
@login_required
def admin_organizations():

    organizations = Organization.query.order_by(
        Organization.name
    ).all()

    return render_template(
        "admin/organizations.html",
        organizations=organizations
    )


@app.route("/admin/organizations/add", methods=["GET", "POST"])
@login_required
def admin_add_organization():

    categories = Category.query.order_by(Category.name).all()
    floors = Floor.query.order_by(Floor.number).all()

    if request.method == "POST":

        organization = Organization(
            name=request.form["name"],
            description=request.form["description"],
            room=request.form["room"],
            working_hours=request.form["working_hours"],
            phone=request.form["phone"],
            website=request.form["website"],
            image=request.form["image"],
            logo=request.form["logo"],
            category_id=request.form["category_id"],
            floor_id=request.form["floor_id"]
        )

        db.session.add(organization)
        db.session.commit()

        return redirect(url_for("admin_organizations"))

    return render_template(
        "admin/add_organization.html",
        categories=categories,
        floors=floors
    )


@app.route("/admin/organizations/edit/<int:organization_id>", methods=["GET", "POST"])
@login_required
def admin_edit_organization(organization_id):

    organization = Organization.query.get_or_404(organization_id)
    categories = Category.query.order_by(Category.name).all()
    floors = Floor.query.order_by(Floor.number).all()

    if request.method == "POST":

        organization.name = request.form["name"]
        organization.description = request.form["description"]
        organization.room = request.form["room"]
        organization.working_hours = request.form["working_hours"]
        organization.phone = request.form["phone"]
        organization.website = request.form["website"]
        organization.image = request.form["image"]
        organization.logo = request.form["logo"]
        organization.category_id = request.form["category_id"]
        organization.floor_id = request.form["floor_id"]

        db.session.commit()

        return redirect(url_for("admin_organizations"))

    return render_template(
        "admin/edit_organization.html",
        organization=organization,
        categories=categories,
        floors=floors
    )


@app.route("/admin/organizations/delete/<int:organization_id>", methods=["GET", "POST"])
@login_required
def admin_delete_organization(organization_id):

    organization = Organization.query.get_or_404(organization_id)

    if request.method == "POST":
        db.session.delete(organization)
        db.session.commit()
        return redirect(url_for("admin_organizations"))

    return render_template(
        "admin/delete_organization.html",
        organization=organization
    )


@app.route("/admin/news")
@login_required
def admin_news():

    news = News.query.order_by(
        News.created_at.desc()
    ).all()

    return render_template("admin/news.html", news=news)


@app.route("/admin/news/add", methods=["GET", "POST"])
@login_required
def admin_add_news():

    if request.method == "POST":

        image = request.files.get("image")

        image_filename = None

        if image and image.filename:

            image_filename = image.filename

            image.save(
                os.path.join(
                    app.root_path,
                    "static",
                    "images",
                    "news",
                    image_filename
                )
            )

        news = News(
            title=request.form["title"],
            short_description=request.form["short_description"],
            content=request.form["content"],
            image=image_filename,
            created_at=datetime.strptime(
                request.form["created_at"],
                "%Y-%m-%d"
            )
        )

        db.session.add(news)
        db.session.commit()

        return redirect(url_for("admin_news"))

    return render_template("admin/add_news.html")


@app.route("/admin/news/edit/<int:news_id>", methods=["GET", "POST"])
@login_required
def admin_edit_news(news_id):

    news = News.query.get_or_404(news_id)

    if request.method == "POST":

        news.title = request.form["title"]
        news.short_description = request.form["short_description"]
        news.content = request.form["content"]

        image = request.files.get("image")

        if image and image.filename:

            image_filename = image.filename

            image.save(
                os.path.join(
                    app.root_path,
                    "static",
                    "images",
                    "news",
                    image_filename
                )
            )

            news.image = image_filename

        news.created_at = datetime.strptime(
            request.form["created_at"], "%Y-%m-%d"
        )

        db.session.commit()

        return redirect(url_for("admin_news"))

    return render_template("admin/edit_news.html", news=news)


@app.route("/admin/news/delete/<int:news_id>", methods=["GET", "POST"])
@login_required
def admin_delete_news(news_id):

    news = News.query.get_or_404(news_id)

    if request.method == "POST":
        db.session.delete(news)
        db.session.commit()
        return redirect(url_for("admin_news"))

    return render_template("admin/delete_news.html", news=news)

@app.route("/map")
def mall_map():

    floors = Floor.query.order_by(
        Floor.number
    ).all()

    selected_floor = request.args.get(
        "floor",
        default=1,
        type=int
    )

    current_floor = Floor.query.filter_by(
        number=selected_floor
    ).first()

    organizations = (
        current_floor.organizations if current_floor else []
    )

    return render_template(

        "map.html",

        floors=floors,

        selected_floor=selected_floor,

        organizations=organizations

    )

@app.route("/subscribe", methods=["POST"])
def subscribe():
    # [AI-assisted] Маршрут подписки добавлен при код-ревью перед защитой:
    # модель Subscriber существовала, но не была подключена к интерфейсу.

    email = request.form.get("email", "").strip()

    redirect_url = request.referrer or url_for("index")

    if not email or not EMAIL_PATTERN.match(email):
        return redirect(f"{redirect_url}?subscribe=invalid")

    existing = Subscriber.query.filter_by(email=email).first()

    if existing:
        return redirect(f"{redirect_url}?subscribe=exists")

    subscriber = Subscriber(email=email)

    db.session.add(subscriber)
    db.session.commit()

    return redirect(f"{redirect_url}?subscribe=ok")


if __name__ == "__main__":
    app.run(debug=True)