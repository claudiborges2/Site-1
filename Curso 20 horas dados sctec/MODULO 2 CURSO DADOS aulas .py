
#criando uma serie
data = { 'nome': ['João', 'Maria', 'Pedro', 'Ana'],
            'idade': [25, 30, 35, 40],
            'cidade': ['São Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Curitiba']
            
}
df = pd.dataframe(data)

print(df)

print(df['nome'])

 #acessando uma linha 

print(df.loc[0])
        
#acesso valor especifico)
print(df.loc[0, 'nome'])