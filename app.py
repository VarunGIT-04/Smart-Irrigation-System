from flask import Flask,render_template
from routes.irrigation_routes import bp
from database.db import init_db
def create_app(test_config=None):
 app=Flask(__name__); app.config.from_object('config'); app.config['SECRET_KEY']=app.config.get('SECRET_KEY')
 if test_config: app.config.update(test_config)
 app.register_blueprint(bp)
 @app.errorhandler(404)
 def not_found(_): return render_template('404.html'),404
 with app.app_context(): init_db()
 return app
app=create_app()
if __name__=='__main__': app.run(debug=True)
