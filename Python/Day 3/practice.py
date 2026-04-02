class User(Base)
    __tablename__ = "user"

    id = Column(Integer , Primary_key = True nullable = False )
    name = Column(String(50) , Default = "Bob")
    email = Column(String, nullable = False)
    password = Column(String, nullable = False)


