from flask import Blueprint, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename
import os

# Database
from models.database import mongo

order_bp = Blueprint('order', __name__)

UPLOAD_FOLDER = "static/uploads"

@order_bp.route("/order", methods=["GET", "POST"])
def order():

    if request.method == "POST":

        nama = request.form.get("nama")
        whatsapp = request.form.get("whatsapp")
        produk = request.form.get("produk")
        jumlah = request.form.get("jumlah")
        ukuran = request.form.get("ukuran")
        catatan = request.form.get("catatan")

        # Upload file
        file = request.files.get("desain")

        nama_file = None

        if file and file.filename != "":

            nama_file = secure_filename(file.filename)

            file.save(os.path.join(UPLOAD_FOLDER, nama_file))

        # Simpan ke MongoDB
        mongo.db.orders.insert_one({
            "nama_customer": nama,
            "whatsapp": whatsapp,
            "produk": produk,
            "jumlah": jumlah,
            "ukuran": ukuran,
            "catatan": catatan,
            "file_desain": nama_file,
            "status": "pending"
        })

        return redirect(url_for("order.sukses"))

    return render_template("order.html")


@order_bp.route("/sukses")
def sukses():
    return render_template("sukses.html")