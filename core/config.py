from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # app identify
    app_name : str  = "MyApp"

#  database connection  
    database_url : str = "postgresql+psycopg://postgres:garv3908f@localhost:5432/grv_db"


    class config :
        env_file = ".env"

        # This is used for security purpose , in our current code we had just written our db pass ,so when we have  to make it secure we will add the pass or the db_url in the env file. so nobody can know the info about our db 
setting = Settings()

