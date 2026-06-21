import os
from flask import Flask, jsonify, render_template, request
from services.records import add_record, get_summary, init_db, list_records

PROJECT_TITLE = "veri bilimi: Veri Toplama ve Doğrulama Merkezi 2"
PROJECT_DESCRIPTION = "\"veri bilimi\" odağında çalışan bu uygulama, CSV veya JSON dosyalarını yükler, alan doğrulaması yapar ve temizlenmiş kayıtları SQLite içinde saklar. Kullanıcı için teslim biçimi WEB olarak seçilmiştir; sonuçlar yerel örnek veriyle ölçülebilir biçimde üretilir."
PROJECT_CATEGORY = "veri bilimi"

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(DATABASE=os.path.join(app.instance_path, 'project.db'))
    if test_config:
        app.config.update(test_config)
    os.makedirs(app.instance_path, exist_ok=True)
    init_db(app.config['DATABASE'])

    @app.get('/')
    def index():
        return render_template('index.html', title=PROJECT_TITLE, description=PROJECT_DESCRIPTION, category=PROJECT_CATEGORY)

    @app.get('/health')
    def health():
        return jsonify({'ok': True, 'service': PROJECT_TITLE, 'database': 'ready'})

    @app.get('/api/records')
    def records():
        return jsonify(list_records(app.config['DATABASE']))

    @app.post('/api/records')
    def create_record():
        payload = request.get_json(silent=True) or {}
        name = str(payload.get('name', '')).strip()
        if not name or len(name) > 120:
            return jsonify({'error': 'name is required and must be at most 120 characters'}), 400
        try:
            value = float(payload.get('value', 0))
        except (TypeError, ValueError):
            return jsonify({'error': 'value must be numeric'}), 400
        return jsonify(add_record(app.config['DATABASE'], name, value)), 201

    @app.get('/api/summary')
    def summary():
        return jsonify(get_summary(app.config['DATABASE']))
    return app

app = create_app()
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=int(os.environ.get('PORT', '8000')), debug=False)
