import os
from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename

from backend.utils.file_utils import allowed_file

upload_bp = Blueprint("upload", __name__)


@upload_bp.route("/", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400

    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    if file and allowed_file(file.filename, current_app.config["ALLOWED_EXTENSIONS"]):
        filename = secure_filename(file.filename)
        save_path = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
        os.makedirs(current_app.config["UPLOAD_FOLDER"], exist_ok=True)
        file.save(save_path)
        return jsonify({"message": "File uploaded", "path": save_path}), 201

    return jsonify({"error": "File type is not allowed"}), 400
