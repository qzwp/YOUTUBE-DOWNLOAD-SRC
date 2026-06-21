from flask import Flask, request, send_file, jsonify
import subprocess, os, uuid

app = Flask(__name__)
DL_DIR = "downloads"
os.makedirs(DL_DIR, exist_ok=True)

@app.route("/download", methods=["GET"])
def download():
    url = request.args.get("url")
    if not url:
        return jsonify({"error": "missing url param"}), 400

    out_path = os.path.join(DL_DIR, f"{uuid.uuid4()}.mp4")
    try:
        subprocess.run(
            ["yt-dlp", "-f", "best", "-o", out_path, url],
            check=True
        )
        return send_file(out_path, as_attachment=True, download_name="video.mp4")
    except subprocess.CalledProcessError as e:
        return jsonify({"error": str(e)}), 500
    finally:
        if os.path.exists(out_path):
            try:
                os.remove(out_path)
            except Exception:
                pass

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
