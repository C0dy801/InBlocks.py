import pygame as py
import sys
import random

py.init()

#Configuraciones
Screen = py.display.set_mode((800,600)) #--Altura y anchura
py.display.set_caption('InBlocks')
time = py.time.Clock()
running = True
dt = 0
text = py.font.Font(None,80)
text_2 = py.font.Font(None,80)
text_surface = text.render("YOU DIE",True,"red")
text_surface_2 = text.render("Press space for respawn",True,"red")
frecuencia_spawn = 30
ultimo_spawn = py.time.get_ticks()
#image = py.image.load(r"eyes.jpg")

#Vida y modo de juego
player_alive = True
player2_alive = True
game_over = False
pantall_over = False


#personaje
class mr_kat:
    def __init__(self):
        global player_pos
        self.radio = 5
        self.x = 400
        self.y = 300
        self.rect = py.Rect(0, 0, self.radio * 2, self.radio * 2)
    def dibujar(self,Screen):
        if player_alive:
            py.draw.circle(Screen,"white",(self.x,self.y),self.radio)
            self.rect.center = (self.x,self.y)
Kat = mr_kat()

#Personaje secundario
class katty:
    def __init__(self):
        global player_pos
        self.radio = 5
        self.x = 400
        self.y = 300
        self.rect = py.Rect(0, 0, self.radio * 2, self.radio * 2)
    def dibujar(self,Screen):
        if player2_alive:
            py.draw.circle(Screen,"black",(self.x,self.y),self.radio)
            self.rect.center = (self.x,self.y)
Katty = katty()

#Enemigos
class enemys:
    def __init__(self):
        global enemy
        self.radio = 10
        self.velocidad = 8
        self.x = random.randint(0,800)
        self.y = 20
        self.rect = py.Rect(0,0, self.radio * 2, self.radio * 2)
    def dibujar(self,Screen):
        if not game_over:
            self.rect.center = (self.x, self.y)
            py.draw.circle(Screen,"red",(self.x,self.y),self.radio)
    def mover(self):
        self.y+=self.velocidad

#Lista de aparecion de enemigos
enemy_list=[]
for i in range(30):
    Enemy = enemys()
    enemy_list.append(Enemy)
#Bucle del juego
while running:
    for event in py.event.get():
        if event.type == py.QUIT:
            running = False
            sys.exit

    #Teclas
    keys = py.key.get_pressed()
    #Jugadores vivos
    kat_alive = py.font.Font(None,20)
    kat_text = kat_alive.render(f"Kat alive: {player_alive}",True,"white")
    katty_alive = py.font.Font(None,20)
    katty_text = katty_alive.render(f"Katty alive: {player2_alive}",True,"white")

    #Juego en progreso
    Screen.fill(('purple'))
    Screen.blit(kat_text,(5,1))
    Screen.blit(katty_text,(5,15))
    Kat.dibujar(Screen)
    Katty.dibujar(Screen)
    #Tiempo de salida de los enemigos
    if not game_over:
        tiempo_now = py.time.get_ticks()
        if tiempo_now - ultimo_spawn > frecuencia_spawn:
            enemy_list.append(enemys())
            ultimo_spawn = tiempo_now
    #Spawn de enemigos
    for e in enemy_list[:]:
        e.dibujar(Screen)
        e.mover()

        #Limite del mapa de enemigos
        if e.y>1800:
            if e in enemy_list:
                enemy_list.remove(e) #Si sobrepasan el limete se eliman

        #Game over
        if game_over:
            if e in enemy_list:
                enemy_list.remove(e)
        #Colisiones
        if player_alive and Kat.rect.colliderect(e.rect):
            player_alive = False
        if player2_alive and Katty.rect.colliderect(e.rect):
            player2_alive = False

        if player2_alive==False and player_alive == False:
            game_over = True
            pantall_over = True

    #Pantalla de muerte
    if pantall_over:
        Screen.fill(('black'))
        Screen.blit(text_surface,(300,200))
        Screen.blit(text_surface_2,(100,300))
    #Teclas de mr kat
    if keys[py.K_w]:
        Kat.y -= 300 * dt
    if keys[py.K_s]:
        Kat.y += 300 * dt
    if keys[py.K_a]:
        Kat.x -= 300 * dt
    if keys[py.K_d]:
        Kat.x += 300 * dt


    #Teclas de kitty
    if keys[py.K_UP]:
        Katty.y -= 300 * dt
    if keys[py.K_DOWN]:
        Katty.y += 300 * dt
    if keys[py.K_LEFT]:
        Katty.x -= 300 * dt
    if keys[py.K_RIGHT]:
        Katty.x += 300 * dt
    #Volver a jugar
    if keys[py.K_SPACE]:
        if game_over ==True and player_alive == False and player2_alive == False:
            Kat.x = 400
            Kat.y = 300
            Katty.x = 400
            Katty.y =300
            game_over=False
            player_alive=True
            pantall_over = False
            player2_alive = True
        else:
            print("el juego no esta en game_over")

    #Limite del mapa
    #----------------------------------------------------------------
    #Mr kat limites
    Kat.x = max(Kat.radio, min(Kat.x, Screen.get_width() - Kat.radio))
    Kat.y = max(Kat.radio, min(Kat.y, Screen.get_height() - Kat.radio))
    #----------------------------------------------------------------
    #Katty limites
    Katty.x = max(Katty.radio, min(Katty.x,Screen.get_width()-Katty.radio))
    Katty.y = max(Katty.radio,min(Katty.y,Screen.get_height()-Katty.radio))
    py.display.flip()
    dt = time.tick(60)/1000
py.quit()