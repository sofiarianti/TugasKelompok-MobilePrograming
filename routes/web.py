from flask import Blueprint
from controllers.wisata_controller import get_all_wisata, add_wisata, update_wisata, delete_wisata

web = Blueprint("web", __name__)

# Endpoint API
web.route("/", methods=["GET"])(get_all_wisata)
web.route("/wisata/insert", methods=["POST"])(add_wisata)
web.route("/wisata/update/<int:id_wisata>", methods=["PUT"])(update_wisata)
web.route("/wisata/delete/<int:id_wisata>", methods=["DELETE"])(delete_wisata)