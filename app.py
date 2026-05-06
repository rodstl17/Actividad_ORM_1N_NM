from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///libreria.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Tabla intermedia N:M
lg = db.Table(
    "libro_genero",
    db.Column("libro_id", db.Integer, db.ForeignKey("libros.id"), primary_key=True),
    db.Column("genero_id", db.Integer, db.ForeignKey("generos.id"), primary_key=True)
)

class Autor(db.Model):
    __tablename__ = "autores"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100), nullable=False)

    ls = db.relationship(
        "Libro",
        backref="autor",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Autor(nombre={self.nombre}, nacionalidad={self.nacionalidad})>"

class Libro(db.Model):
    __tablename__ = "libros"

    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    anio = db.Column(db.Integer, nullable=False)

    autor_id = db.Column(db.Integer, db.ForeignKey("autores.id"), nullable=False)

    gs = db.relationship(
        "Genero",
        secondary=lg,
        backref="ls"
    )

    def __repr__(self):
        return f"<Libro(titulo={self.titulo}, anio={self.anio})>"

class Genero(db.Model):
    __tablename__ = "generos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)

    def __repr__(self):
        return f"<Genero(nombre={self.nombre})>"

# Crear base de datos
def init_db():
    with app.app_context():
        db.drop_all()
        db.create_all()

        print("Base de datos creada")

# Insertar datos
def insertar_datos():
    with app.app_context():

        a1 = Autor(nombre="Isaac Asimov", nacionalidad="Rusa")
        a2 = Autor(nombre="George Orwell", nacionalidad="Britanica")
        a3 = Autor(nombre="Gabriel Garcia Marquez", nacionalidad="Colombiana")

        g1 = Genero(nombre="Ciencia")
        g2 = Genero(nombre="Ficcion")
        g3 = Genero(nombre="Historia")
        g4 = Genero(nombre="Tecnologia")

        l1 = Libro(titulo="Fundacion", anio=1951, autor=a1)
        l2 = Libro(titulo="Yo Robot", anio=1950, autor=a1)
        l3 = Libro(titulo="1984", anio=1949, autor=a2)
        l4 = Libro(titulo="Rebelion en la granja", anio=1945, autor=a2)
        l5 = Libro(titulo="Cien años de soledad", anio=1967, autor=a3)

        l1.gs.append(g1)
        l1.gs.append(g2)

        l2.gs.extend([g1, g4])

        l3.gs.append(g2)

        l4.gs.extend([g2, g3])

        l5.gs.append(g2)

        db.session.add_all([
            a1, a2, a3,
            g1, g2, g3, g4,
            l1, l2, l3, l4, l5
        ])

        db.session.commit()

        print("Datos insertados")

# Consultar datos
def consultar_datos():
    with app.app_context():

        as_ = Autor.query.all()
        ls = Libro.query.all()
        gs = Genero.query.all()

        print("\nAutores")
        print("============================================")

        for a in as_:
            print(f"ID: {a.id}")
            print(f"Nombre: {a.nombre}")
            print(f"Nacionalidad: {a.nacionalidad}")
            print("*------------------------------------------*")

        print("\nLibros")
        print("============================================")

        for l in ls:
            print(f"ID: {l.id}")
            print(f"Titulo: {l.titulo}")
            print(f"Año: {l.anio}")
            print(f"Autor: {l.autor.nombre}")

            print("Generos:")
            for g in l.gs:
                print(f"- {g.nombre}")

            print("*------------------------------------------*")

        print("\nGeneros")
        print("============================================")

        for g in gs:
            print(f"ID: {g.id}")
            print(f"Nombre: {g.nombre}")
            print("*------------------------------------------*")

# Actualizar datos
def actualizar_datos():
    with app.app_context():

        l = Libro.query.filter_by(titulo="1984").first()

        if l:
            l.titulo = "1984 Actualizado"

            db.session.commit()

            print("\nLibro actualizado")

# Eliminar datos
def eliminar_datos():
    with app.app_context():

        a = Autor.query.filter_by(nombre="Isaac Asimov").first()

        if a:
            db.session.delete(a)

            db.session.commit()

            print("\nAutor eliminado")

if __name__ == "__main__":
    init_db()
    insertar_datos()
    print("\n*************************************************")
    print("\nDatos de prueba")
    print("\n*************************************************")
    consultar_datos()
    actualizar_datos()
    print("\n*************************************************")
    print("\nDatos de prueba modificados")
    print("\n*************************************************")
    consultar_datos()
    eliminar_datos()
    print("\n*************************************************")
    print("\nDatos de prueba despues de eliminar")
    print("\n*************************************************")
    consultar_datos()