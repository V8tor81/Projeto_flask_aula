from app import db
import sqlalchemy as sa
from app.models import Post


class PostController:
    def salvar(form):
        try:
            post = Post()
            form.populate_obj(post)
            
            db.session.add(post)
            db.session.commit()
            return True
        except Exception as e:
            db.session.rollback()
            return False
    
    
    def listar_mensagem():
        query = sa.select(Post)
        post = db.session.scalars(query)
        return post
    
    
    
            
            
   