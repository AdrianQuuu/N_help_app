from database import Base, engine


#usuwanie wszystkich tabel w bazie danych
Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

print("Baza została zresetowana.")

