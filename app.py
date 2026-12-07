import streamlit as st
import json
from pathlib import Path
from urllib.parse import quote
st.set_page_config(page_title='AMAPE PARFUMS',page_icon='✨',layout='wide')
st.markdown('''<style>.stApp{background:#101010;color:#f5e9d0} h1,h2,h3{color:#d4af67!important} .stButton button{border:1px solid #b99a55;color:#d4af67;background:#222} </style>''',unsafe_allow_html=True)
products=json.loads(Path(__file__).with_name('produtos.json').read_text())
cart=st.session_state.setdefault('cart',{})
st.title('AMAPE PARFUMS')
st.caption('Mais que Perfumes. Presença.')
st.info('Protótipo demonstrativo — produtos, preços e imagens devem ser conferidos antes de vender.')
page=st.radio('Navegação',['Início','Catálogo','Guia olfativo','Carrinho'],horizontal=True)
if page=='Início':
 st.header('Sua essência. Sua presença.')
 st.write('Explore fragrâncias importadas e árabes.')
 st.write('Masculinos · Femininos · Unissex · Miniaturas')
if page in ['Início','Catálogo','Guia olfativo']:
 items=products
 if page=='Catálogo':
  q=st.text_input('Pesquisar perfume'); cat=st.selectbox('Categoria',['Todos','Masculino','Feminino','Unissex','Miniatura']); limit=st.slider('Preço máximo',0,1000,1000)
  items=[p for p in items if q.lower() in (p['nome']+' '+p['marca']).lower() and (cat=='Todos' or p['categoria']==cat) and p['preco']<=limit]
 if page=='Guia olfativo':
  family=st.selectbox('Qual perfil prefere?',['Todos','Amadeirado','Floral','Oriental']); items=[p for p in items if family=='Todos' or p['familia']==family]
 if not items: st.warning('Nenhum perfume encontrado.')
 cols=st.columns(3)
 for i,p in enumerate(items):
  with cols[i%3]:
   with st.container(border=True):
    st.caption(p['marca']); st.subheader(p['nome']); st.write(p['categoria']+' · '+p['familia']); st.write(f"R$ {p['preco']:.2f}"); st.caption('Foto e notas olfativas a cadastrar')
    if st.button('Adicionar ao carrinho',key=p['id']): cart[p['id']]=cart.get(p['id'],0)+1; st.toast('Adicionado')
else:
 total=0; lines=[]
 for p in products:
  n=cart.get(p['id'],0)
  if n:
   st.write(f"{p['nome']} — {n} × R$ {p['preco']:.2f}"); total+=n*p['preco']; lines.append(f"{n}x {p['nome']}")
   if st.button('Remover uma unidade',key='r'+p['id']): cart[p['id']]-=1; st.rerun()
 st.subheader(f'Total: R$ {total:.2f}')
 if lines:
  msg='Olá! Gostaria de consultar este pedido: '+', '.join(lines)
  st.code(msg,language=None)
  phone=st.secrets.get('whatsapp','') if Path('.streamlit/secrets.toml').exists() else ''
  if phone: st.link_button('Consultar pelo WhatsApp','https://wa.me/'+phone+'?text='+quote(msg))
  else: st.caption('WhatsApp oficial ainda não configurado.')
