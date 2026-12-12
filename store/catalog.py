# Catálogo demonstrativo. Edite os itens, preços e descrições neste arquivo.
# Esta loja foi preparada para roupas e equipamentos esportivos.
PRODUCTS = [
    {"slug":"camiseta-performance","name":"Camiseta Performance","category":"Roupas","price":79.90,"description":"Camiseta leve para treinos e uso diário.","emoji":"👕"},
    {"slug":"regata-training","name":"Regata Training","category":"Roupas","price":59.90,"description":"Regata confortável com tecido respirável.","emoji":"🎽"},
    {"slug":"shorts-esportivo","name":"Shorts Esportivo","category":"Roupas","price":89.90,"description":"Shorts versátil para musculação e corrida.","emoji":"🩳"},
    {"slug":"luva-musculacao","name":"Luva de Musculação","category":"Equipamentos","price":49.90,"description":"Mais aderência e conforto durante os exercícios.","emoji":"🧤"},
    {"slug":"cinto-treino","name":"Cinto de Treino","category":"Equipamentos","price":119.90,"description":"Acessório de suporte para treinos de força.","emoji":"🏋️"},
    {"slug":"corda-pular","name":"Corda de Pular","category":"Equipamentos","price":39.90,"description":"Corda ajustável para condicionamento físico.","emoji":"➰"},
]
def get_product(slug):
    return next((p for p in PRODUCTS if p["slug"] == slug), None)
