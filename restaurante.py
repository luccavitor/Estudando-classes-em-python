class Restaurante:
  # Fazendo uma lista dos restaurantes
  restaurantes = []

  #Adicionar o init: todo restaurante terá esses atributos
  def __init__(self,nome,categoria):
    self._nome = nome.title()
    self.categoria = categoria.upper()
    self._ativo = False #_ para não acessar ele direto,para ele virar um atributo privado,para ninguém ficar mudando
    #Pegar a lista dos restaurantes e toda vez que criar um objeto colocar dentro da lista
    #Nesse caso todo restaurante novo é para colocar dentro da classe Restaurante
    Restaurante.restaurantes.append(self)

  #Para mostrar esse objeto em forma de texto sem usar o var ou o dir(biblioteca)
  def __str__(self):
    return f'{self.nome} | {self.categoria}'

  #Listar todos os restaurantes que está na lista
  # @classmethod: Um botão mágico na classe que serve para criar novos objetos de um jeito diferente do padrão.
  @classmethod
  def listar_restaurantes(cls):
    print(f'{'Nome do restaurante'.ljust(25)} | {'Categoria'.ljust(25)} | {'Status'}')
    for restaurante in cls.restaurantes:
        print(f'{restaurante._nome.ljust(25)} | {restaurante.categoria.ljust(25)} | {restaurante.ativo}')
  
  #A property cria um disfarce: por fora, parece uma variável comum; por dentro, 
  #ela executa uma função secreta toda vez que alguém tenta olhar ou mudar o valor dela.

  #Sempre que utilizar a palavra property é para modificar a maneira que ele vai ser lido
  @property
  def ativo(self):
    return '⌧' if self._ativo else '☐'
  
  # Método para deixar os restaurantes ativos
  def alterar_estado(self):
    self._ativo = not self._ativo

restaurante_praca = Restaurante('Praca','Gourmet')
restaurante_praca.alterar_estado()
restaurante_pizza = Restaurante('Pizza Express','Italiana')

#Classe Restaurante para listar os restaurantes que tem dentro dela
Restaurante.listar_restaurantes()
