import requests
import pandas as pd
from sqlalchemy import create_engine

#===== EXTRAÇÃO =======
url = 'https://jsonplaceholder.typicode.com/posts'
response = requests.get(url)
dados = response.json()

print('EXTRAÇÃO REALIZADA COM SUCESSO')

#====== TRANSFORMAÇÃO ======
df = pd.DataFrame(dados) 
df = df[['userId','id','title']]
df.columns= [
    'id_usuario',
    'id_post',
    'titulo'
]

df['titulo'] = df['titulo'].str.upper()
df['origem'] = 'API POSTS'

print('TRANSFORMAÇÃO CONCLUÍDA')

#======= LOAD =======
engine = create_engine('postgresql://neondb_owner:npg_W5jEnr7fLKcD@ep-holy-night-ac34iu6h-pooler.sa-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require')
df.to_sql(
    'posts_api2',
    engine,
    if_exists='replace',
    index=False
)

print('ETL FINALIZADO')