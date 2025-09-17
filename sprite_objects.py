import pygame
import math
import time
import random

class Spritesheet:
    def __init__(self, file):
        self.sheet = pygame.image.load(file).convert()

    def get_sprite(self, x, y, width, height):
        sprite = pygame.Surface([width, height])
        sprite.blit(self.sheet, (0, 0), (x, y, width, height))
        sprite.set_colorkey((0, 0, 0))
        return sprite


class Player_1(pygame.sprite.Sprite):
    def __init__(self, game, x, y):

        TILESIZE = 32

        self.game = game
        self.cross_left_1_cooldown = 0
        self.cross_right_1_cooldown = 0
        self.stepback_1_cooldown = 0

        if self.game.p1 == 'Chris':
            self.looking_away = Spritesheet('./objects/chris/Chris looking away.png')
            self.looking_left = Spritesheet('./objects/chris/Chris looking left.png')
            self.looking_right = Spritesheet('./objects/chris/Chriss looking right.png')
            self.regular_standing = Spritesheet('./objects/chris/Chris regular standing.png')
            self.shooting = Spritesheet('./objects/chris/Chris shooting bbal.png')
            self.left_left = Spritesheet('./objects/chris/Chris left left foot forward.png')
            self.left_right = Spritesheet('./objects/chris/Chris left right foot forward.png')
            self.right_left = Spritesheet('./objects/chris/Chris right left foot forward.png')
            self.right_right = Spritesheet('./objects/chris/Chris right right foot forward.png')
            self.away_left = Spritesheet('./objects/chris/Chris looking away left foot forward.png')
            self.away_right = Spritesheet('./objects/chris/Chris looking away right foot forward.png')
            self.right_foot_creep = Spritesheet('./objects/chris/Chris right foot forward.png')
            self.left_foot_creep = Spritesheet('./objects/chris/Chris left foot forward.png')

        if self.game.p1 == 'Daniel':
            self.looking_away = Spritesheet('./objects/daniel/Daniel looking away.png')
            self.looking_left = Spritesheet('./objects/daniel/Daniel looking left.png')
            self.looking_right = Spritesheet('./objects/daniel/Daniel looking right.png')
            self.regular_standing = Spritesheet('./objects/daniel/Daniel regular standing.png')
            self.shooting = Spritesheet('./objects/daniel/Daniel bbal shooting.png')
            self.left_left = Spritesheet('./objects/daniel/Daniel left left foot forward.png')
            self.left_right = Spritesheet('./objects/daniel/Daniel left right foot forward.png')
            self.right_left = Spritesheet('./objects/daniel/Daniel right left foot forward.png')
            self.right_right = Spritesheet('./objects/daniel/Daniel right right foot forward.png')
            self.away_left = Spritesheet('./objects/daniel/Daniel facing away left foot forward.png')
            self.away_right = Spritesheet('./objects/daniel/Daniel facing away right foot forward.png')
            self.right_foot_creep = Spritesheet('./objects/daniel/Daniel right foot forward.png')
            self.left_foot_creep = Spritesheet('./objects/daniel/Daniel left foot forward.png')

        if self.game.p1 == 'Rishee':
            self.looking_away = Spritesheet('./objects/Rishee/Rishee-looking backwards.png')
            self.looking_left = Spritesheet('./objects/Rishee/Rishee facing left.png')
            self.looking_right = Spritesheet('./objects/Rishee/Rishee-facing right.png')
            self.regular_standing = Spritesheet('./objects/Rishee/Rishee-regular standing.png')
            self.shooting = Spritesheet('./objects/Rishee/Rishee-looking away shooting.png')
            self.left_left = Spritesheet('./objects/Rishee/rishee facing left left foot forward.png')
            self.left_right = Spritesheet('./objects/Rishee/Rishee left right foot forward.png')
            self.right_left = Spritesheet('./objects/Rishee/Rishee-facing right left foot forward.png')
            self.right_right = Spritesheet('./objects/Rishee/Rishee-facing right right foot forward.png')
            self.away_left = Spritesheet('./objects/Rishee/Rishee-looking away left foot forward.png')
            self.away_right = Spritesheet('./objects/Rishee/Rishee-looking away right foot forward.png')
            self.right_foot_creep = Spritesheet('./objects/Rishee/Rishee-right foot forward.png')
            self.left_foot_creep = Spritesheet('./objects/Rishee/Rishee-left foot forward.png')

        if self.game.p1 == 'Alex':
            self.looking_away = Spritesheet('./objects/Alex/Alex looking away.png')
            self.looking_left = Spritesheet('./objects/Alex/Alex looking left.png')
            self.looking_right = Spritesheet('./objects/Alex/Alex looking right.png')
            self.regular_standing = Spritesheet('./objects/Alex/Alex facing forward.png')
            self.shooting = Spritesheet('./objects/Alex/Alex bbal shooting.png')
            self.left_left = Spritesheet('./objects/Alex/Alex left left foot forward.png')
            self.left_right = Spritesheet('./objects/Alex/Alex left right foot forward.png')
            self.right_left = Spritesheet('./objects/Alex/Alex right left foot forward.png')
            self.right_right = Spritesheet('./objects/Alex/Alex right right foot forward.png')
            self.away_left = Spritesheet('./objects/Alex/Alex looking away left foot forward.png')
            self.away_right = Spritesheet('./objects/Alex/Alex looking away right foot forward.png')
            self.right_foot_creep = Spritesheet('./objects/Alex/Alex right foot forward.png')
            self.left_foot_creep = Spritesheet('./objects/Alex/Alex left foot forward.png')

        self._layer = 3
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*TILESIZE
        self.y = y*TILESIZE
        self.width = TILESIZE*4
        self.height = TILESIZE*4

        self.x_change = 0
        self.y_change = 0

        if self.game.P1_Has_Ball:
            self.facing = 'up'
        else:
            self.facing = 'down'

        self.ani_loop = 1

        self.image = self.looking_away.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

    def update(self):
        self.movement()
        self.animate()
        global x1
        global y1
        x1 = self.rect.x
        y1 = self.rect.y

        self.y_change = 0
        self.x_change = 0

    def movement(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            self.rect.x -= 5
            self.facing = 'left'
            self.x_change = -1
        if keys[pygame.K_RIGHT]:
            self.rect.x += 5
            self.facing = 'right'
            self.x_change = 1
        if keys[pygame.K_UP]:
            self.rect.y -= 5
            self.facing = 'up'
            self.y_change = -1
        if keys[pygame.K_DOWN]:
            self.rect.y += 5
            self.facing = 'down'
            self.y_change = 1
        if keys[pygame.K_RSHIFT]:
            if time.time() >= self.cross_right_1_cooldown:
                self.rect.x += 100
                self.facing = 'up'
                self.cross_right_1_cooldown = time.time() + 1
        if keys[pygame.K_RCTRL]:
            if time.time() >= self.stepback_1_cooldown:
                self.rect.y += 100
                self.facing = 'up'
                self.stepback_1_cooldown = time.time() + 1
        if keys[pygame.K_SLASH]:
            if time.time() >= self.cross_left_1_cooldown:
                self.rect.x -= 100
                self.facing = 'up'
                self.cross_left_1_cooldown = time.time() + 1
        if self.game.P1_Has_Ball and keys[pygame.K_RALT]:
            print('ok')
            self.facing = 'up'
            self.game.P1_Has_Ball = False
            Basketball(self.game, self.rect.x, self.rect.y)

    def animate(self):
        downs = [
            self.regular_standing.get_sprite(0, 0, self.width, self.height),
            self.right_foot_creep.get_sprite(0, 0, self.width, self.height),
            self.regular_standing.get_sprite(0, 0, self.width, self.height),
            self.left_foot_creep.get_sprite(0, 0, self.width, self.height)
                ]
        ups = [
            self.looking_away.get_sprite(0, 0, self.width, self.height),
            self.away_left.get_sprite(0, 0, self.width, self.height),
            self.looking_away.get_sprite(0, 0, self.width, self.height),
            self.away_right.get_sprite(0, 0, self.width, self.height)
                ]
        lefts = [
            self.looking_left.get_sprite(0, 0, self.width, self.height),
            self.left_left.get_sprite(0, 0, self.width, self.height),
            self.looking_left.get_sprite(0, 0, self.width, self.height),
            self.left_right.get_sprite(0, 0, self.width, self.height)
                ]
        rights = [
            self.looking_right.get_sprite(0, 0, self.width, self.height),
            self.right_right.get_sprite(0, 0, self.width, self.height),
            self.looking_right.get_sprite(0, 0, self.width, self.height),
            self.right_left.get_sprite(0, 0, self.width, self.height)
                ]
        if self.facing == "down":
            if self.y_change == 0:
                self.image = self.regular_standing.get_sprite(0, 0, self.width, self.height)
            else:
                self.image = downs[math.floor(self.ani_loop)]
                self.ani_loop += 0.08
                if self.ani_loop >= 4:
                    self.ani_loop = 1
        if self.facing == "up":
            if self.y_change == 0:
                self.image = self.looking_away.get_sprite(0, 0, self.width, self.height)
            else:
                self.image = ups[math.floor(self.ani_loop)]
                self.ani_loop += 0.08
                if self.ani_loop >= 4:
                    self.ani_loop = 1
        if self.facing == "left":
            if self.x_change == 0:
                self.image = self.looking_left.get_sprite(0, 0, self.width, self.height)
            else:
                self.image = lefts[math.floor(self.ani_loop)]
                self.ani_loop += 0.1
                if self.ani_loop >= 4:
                    self.ani_loop = 0
        if self.facing == "right":
            if self.x_change == 0:
                self.image = self.looking_right.get_sprite(0, 0, self.width, self.height)
            else:
                self.image = rights[math.floor(self.ani_loop)]
                self.ani_loop += 0.1
                if self.ani_loop >= 4:
                    self.ani_loop = 0


class Player_2(pygame.sprite.Sprite):
    def __init__(self, game, x, y):

        TILESIZE = 32
        self.game = game
        self.cross_left_2_cooldown = 0
        self.cross_right_2_cooldown = 0
        self.stepback_2_cooldown = 0

        if self.game.p2 == 'Chris':
            self.looking_away = Spritesheet('./objects/chris/Chris looking away.png')
            self.looking_left = Spritesheet('./objects/chris/Chris looking left.png')
            self.looking_right = Spritesheet('./objects/chris/Chriss looking right.png')
            self.regular_standing = Spritesheet('./objects/chris/Chris regular standing.png')
            self.shooting = Spritesheet('./objects/chris/Chris shooting bbal.png')
            self.left_left = Spritesheet('./objects/chris/Chris left left foot forward.png')
            self.left_right = Spritesheet('./objects/chris/Chris left right foot forward.png')
            self.right_left = Spritesheet('./objects/chris/Chris right left foot forward.png')
            self.right_right = Spritesheet('./objects/chris/Chris right right foot forward.png')
            self.away_left = Spritesheet('./objects/chris/Chris looking away left foot forward.png')
            self.away_right = Spritesheet('./objects/chris/Chris looking away right foot forward.png')
            self.right_foot_creep = Spritesheet('./objects/chris/Chris right foot forward.png')
            self.left_foot_creep = Spritesheet('./objects/chris/Chris left foot forward.png')

        if self.game.p2 == 'Daniel':
            self.looking_away = Spritesheet('./objects/daniel/Daniel looking away.png')
            self.looking_left = Spritesheet('./objects/daniel/Daniel looking left.png')
            self.looking_right = Spritesheet('./objects/daniel/Daniel looking right.png')
            self.regular_standing = Spritesheet('./objects/daniel/Daniel regular standing.png')
            self.shooting = Spritesheet('./objects/daniel/Daniel bbal shooting.png')
            self.left_left = Spritesheet('./objects/daniel/Daniel left left foot forward.png')
            self.left_right = Spritesheet('./objects/daniel/Daniel left right foot forward.png')
            self.right_left = Spritesheet('./objects/daniel/Daniel right left foot forward.png')
            self.right_right = Spritesheet('./objects/daniel/Daniel right right foot forward.png')
            self.away_left = Spritesheet('./objects/daniel/Daniel facing away left foot forward.png')
            self.away_right = Spritesheet('./objects/daniel/Daniel facing away right foot forward.png')
            self.right_foot_creep = Spritesheet('./objects/daniel/Daniel right foot forward.png')
            self.left_foot_creep = Spritesheet('./objects/daniel/Daniel left foot forward.png')

        if self.game.p2 == 'Rishee':
            self.looking_away = Spritesheet('./objects/Rishee/Rishee-looking backwards.png')
            self.looking_left = Spritesheet('./objects/Rishee/Rishee facing left.png')
            self.looking_right = Spritesheet('./objects/Rishee/Rishee-facing right.png')
            self.regular_standing = Spritesheet('./objects/Rishee/Rishee-regular standing.png')
            self.shooting = Spritesheet('./objects/Rishee/Rishee-looking away shooting.png')
            self.left_left = Spritesheet('./objects/Rishee/rishee facing left left foot forward.png')
            self.left_right = Spritesheet('./objects/Rishee/Rishee left right foot forward.png')
            self.right_left = Spritesheet('./objects/Rishee/Rishee-facing right left foot forward.png')
            self.right_right = Spritesheet('./objects/Rishee/Rishee-facing right right foot forward.png')
            self.away_left = Spritesheet('./objects/Rishee/Rishee-looking away left foot forward.png')
            self.away_right = Spritesheet('./objects/Rishee/Rishee-looking away right foot forward.png')
            self.right_foot_creep = Spritesheet('./objects/Rishee/Rishee-right foot forward.png')
            self.left_foot_creep = Spritesheet('./objects/Rishee/Rishee-left foot forward.png')

        if self.game.p2 == 'Alex':
            self.looking_away = Spritesheet('./objects/Alex/Alex looking away.png')
            self.looking_left = Spritesheet('./objects/Alex/Alex looking left.png')
            self.looking_right = Spritesheet('./objects/Alex/Alex looking right.png')
            self.regular_standing = Spritesheet('./objects/Alex/Alex facing forward.png')
            self.shooting = Spritesheet('./objects/Alex/Alex bbal shooting.png')
            self.left_left = Spritesheet('./objects/Alex/Alex left left foot forward.png')
            self.left_right = Spritesheet('./objects/Alex/Alex left right foot forward.png')
            self.right_left = Spritesheet('./objects/Alex/Alex right left foot forward.png')
            self.right_right = Spritesheet('./objects/Alex/Alex right right foot forward.png')
            self.away_left = Spritesheet('./objects/Alex/Alex looking away left foot forward.png')
            self.away_right = Spritesheet('./objects/Alex/Alex looking away right foot forward.png')
            self.right_foot_creep = Spritesheet('./objects/Alex/Alex right foot forward.png')
            self.left_foot_creep = Spritesheet('./objects/Alex/Alex left foot forward.png')

        self._layer = 3
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x * TILESIZE
        self.y = y * TILESIZE
        self.width = TILESIZE * 4
        self.height = TILESIZE * 4

        self.x_change = 0
        self.y_change = 0

        # variable setup for animations
        if not self.game.P1_Has_Ball:
            self.facing = 'up'
        else:
            self.facing = 'down'
        self.ani_loop = 1

        self.image = self.looking_away.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

    def update(self):
        self.movement()
        self.animate()
        global x2
        global y2
        x2 = self.rect.x
        y2 = self.rect.y

        self.y_change = 0
        self.x_change = 0

    def movement(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rect.x -= 5
            self.facing = 'left'
            self.x_change = -1
        if keys[pygame.K_d]:
            self.rect.x += 5
            self.facing = 'right'
            self.x_change = 1
        if keys[pygame.K_w]:
            self.rect.y -= 5
            self.facing = 'up'
            self.y_change = -1
        if keys[pygame.K_s]:
            self.rect.y += 5
            self.facing = 'down'
            self.y_change = 1
        if keys[pygame.K_e]:
            if time.time() >= self.cross_right_2_cooldown:
                self.rect.x += 100
                self.facing = 'up'
                self.cross_right_2_cooldown = time.time() + 1
        if keys[pygame.K_x]:
            if time.time() >= self.stepback_2_cooldown:
                self.rect.y += 100
                self.facing = 'up'
                self.stepback_2_cooldown = time.time() + 1
        if keys[pygame.K_q]:
            if time.time() >= self.cross_left_2_cooldown:
                self.rect.x -= 100
                self.facing = 'up'
                self.cross_left_2_cooldown = time.time() + 1
        if self.game.P2_Has_Ball and keys[pygame.K_f]:
            print('ok')
            self.facing = 'up'
            self.game.P2_Has_Ball = False
            self.game.P2_Just_Shot = True
            Basketball(self.game, self.rect.x, self.rect.y)

    def animate(self):
        downs = [
            self.regular_standing.get_sprite(0, 0, self.width, self.height),
            self.right_foot_creep.get_sprite(0, 0, self.width, self.height),
            self.regular_standing.get_sprite(0, 0, self.width, self.height),
            self.left_foot_creep.get_sprite(0, 0, self.width, self.height)
        ]
        ups = [
            self.looking_away.get_sprite(0, 0, self.width, self.height),
            self.away_left.get_sprite(0, 0, self.width, self.height),
            self.looking_away.get_sprite(0, 0, self.width, self.height),
            self.away_right.get_sprite(0, 0, self.width, self.height)
        ]
        lefts = [
            self.looking_left.get_sprite(0, 0, self.width, self.height),
            self.left_left.get_sprite(0, 0, self.width, self.height),
            self.looking_left.get_sprite(0, 0, self.width, self.height),
            self.left_right.get_sprite(0, 0, self.width, self.height)
        ]
        rights = [
            self.looking_right.get_sprite(0, 0, self.width, self.height),
            self.right_right.get_sprite(0, 0, self.width, self.height),
            self.looking_right.get_sprite(0, 0, self.width, self.height),
            self.right_left.get_sprite(0, 0, self.width, self.height)
        ]
        if self.facing == "down":
            if self.y_change == 0:
                self.image = self.regular_standing.get_sprite(0, 0, self.width, self.height)
            else:
                self.image = downs[math.floor(self.ani_loop)]
                self.ani_loop += 0.08
                if self.ani_loop >= 4:
                    self.ani_loop = 1
        if self.facing == "up":
            if self.y_change == 0:
                self.image = self.looking_away.get_sprite(0, 0, self.width, self.height)
            else:
                self.image = ups[math.floor(self.ani_loop)]
                self.ani_loop += 0.08
                if self.ani_loop >= 4:
                    self.ani_loop = 1
        if self.facing == "left":
            if self.x_change == 0:
                self.image = self.looking_left.get_sprite(0, 0, self.width, self.height)
            else:
                self.image = lefts[math.floor(self.ani_loop)]
                self.ani_loop += 0.1
                if self.ani_loop >= 4:
                    self.ani_loop = 0
        if self.facing == "right":
            if self.x_change == 0:
                self.image = self.looking_right.get_sprite(0, 0, self.width, self.height)
            else:
                self.image = rights[math.floor(self.ani_loop)]
                self.ani_loop += 0.1
                if self.ani_loop >= 4:
                    self.ani_loop = 0


class Court_1(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = -1
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*32
        self.y = y*32
        self.width = 32
        self.height = 32

        self.court_1_img = Spritesheet('./Objects/Court_1.png')
        self.image = self.court_1_img.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y


class Court_2(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = 1
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*32
        self.y = y*32
        self.width = 32
        self.height = 32

        self.court_2_img = Spritesheet('./Objects/Court_2.png')
        self.image = self.court_2_img.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y


class Scoreboard(pygame.sprite.Sprite):
    def __init__(self, game):
        self.game = game
        self._layer = 99999
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)

        #text setup
        self.font = pygame.font.Font('fonts/OpenSans-Bold.ttf', 32)
        self.text = self.font.render(f'{self.game.score_1}    {self.game.score_2}', True, (255, 0, 0))

        self.x = 36*32
        self.y = 22*32
        self.width = 128
        self.height = 64

        self.scoreboard_img = Spritesheet('./Objects/Scoreboard.png')
        self.image = self.scoreboard_img.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
        self.count = 0

        #put text onto the scoreboard
        self.text_rect = self.text.get_rect(center=self.image.get_rect().center)
        self.image.blit(self.text, self.text_rect)

        #should be an update function but I couldn't get it to work.




class hoop(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = 10
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x*32
        self.y = y*32
        self.width = 64
        self.height = 64

        self.hoop_img = Spritesheet('./Objects/hoop.png')
        self.image = self.hoop_img.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y


class Basketball(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.game = game
        self._layer = 100
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)

        self.x = x+48
        self.y = y-16
        self.width = 32
        self.height = 32
        print('wow')
        self.ball_img = Spritesheet('./Objects/Ball.png')
        self.image = self.ball_img.get_sprite(0, 0, self.width, self.height)

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

        self.hoop_x = 624
        self.hoop_y = -5
        self.dist_x = self.hoop_x - self.x
        self.dist_y = self.hoop_y - self.y
        self.x_change = self.dist_x / 30
        self.y_change = self.dist_y / 30
        self.count = 0

        #distance equation to find the distance between the players
        self.player_dist = math.sqrt((x2-x1)**2 + (y2-y1)**2)
        print(self.player_dist)
        self.image_bak = self.image

    def check_if_score(self):
        #This function checks how close the defender is to decide whether or not the shot goes in
        if self.player_dist > 150:
            if random.randint(1, 10) < 10:
                return True
            else:
                return False
        elif self.player_dist > 50:
            if random.randint(1, 10) < 6:
                return True
            else:
                return False
        elif self.player_dist > 15:
            if random.randint(1,10) < 3:
                return True
            else:
                return False
        elif self.player_dist >= 0:
            return False
        else:
            print('Distance error? idk')
            return False

    def update(self):
        #This function runs the movement function to make the ball move
        if (self.count < 30):
            self.movement()
            self.count += 1
            print(self.count)
        else:
            shot = self.check_if_score()
            if shot:
                print('score')
            else:
                print('no score')
            Basketball_2(self.game, shot)
            self.kill()

    def movement(self):
        self.rect.x += self.x_change
        self.rect.y += self.y_change
        self.dist_x = self.hoop_x - self.rect.x
        self.dist_y = self.hoop_y - self.rect.y
        if self.count <= 15:
            self.image = pygame.transform.scale(self.image_bak, (32 + self.count*2, 32 + self.count*2))
        elif self.count > 15:
            self.image = pygame.transform.scale(self.image_bak, (62 - (self.count-15)*2, 62 - (self.count-15)*2))


class Basketball_2(pygame.sprite.Sprite):
    def __init__(self, game, shot):
        self.game = game
        self._layer = 100
        self.groups = self.game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.x = 624
        self.y = -5
        self.ball_img = Spritesheet('./Objects/Ball.png')
        self.image = self.ball_img.get_sprite(0, 0, 32, 32)
        self.shot = shot
        self.miss_direction = random.randint(1, 3)
        self.text_rand = random.randint(1, 3)



        self.count = 0
        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y
        self.done = False
        if self.shot:
            self._layer = 6

        make_sound_1 = pygame.mixer.Sound('Sounds/GREEN.wav')
        make_sound_2 = pygame.mixer.Sound('Sounds/in yo face.wav')
        make_sound_3 = pygame.mixer.Sound('Sounds/Its Good.wav')

        miss_sound_1 = pygame.mixer.Sound('Sounds/whoopsie.wav')
        miss_sound_2 = pygame.mixer.Sound('Sounds/airball.wav')
        miss_sound_3 = pygame.mixer.Sound('Sounds/how i miss.wav')

        #setup for sounds

        if self.shot:
            if self.game.P2_Just_Shot:
                self.game.score_2 += 1
            else:
                self.game.score_1 += 1
            if self.text_rand == 1:
                pygame.mixer.Sound.play(make_sound_1)
            if self.text_rand == 2:
                pygame.mixer.Sound.play(make_sound_2)
            if self.text_rand == 3:
                pygame.mixer.Sound.play(make_sound_3)
        else:
            if self.text_rand == 1:
                pygame.mixer.Sound.play(miss_sound_1)
            if self.text_rand == 2:
                pygame.mixer.Sound.play(miss_sound_2)
            if self.text_rand == 3:
                pygame.mixer.Sound.play(miss_sound_3)


        #setup for text
        self.font = pygame.font.Font('fonts/ComicSans.ttf', 32)
        self.text_miss_1 = self.font.render("Ouch!", True, (0, 0, 0))
        self.text_miss_2 = self.font.render("Oopsie", True, (0, 0, 0))
        self.text_miss_3 = self.font.render("It was the wind!", True, (0, 0, 0))

        self.text_make_1 = self.font.render("BANGGGGG", True, (0, 0, 0))
        self.text_make_2 = self.font.render("KOBE!", True, (0, 0, 0))
        self.text_make_3 = self.font.render("GREEEEEEEEEEN", True, (0, 0, 0))

    def update(self):
        if not self.done:
            self.movement()
        else:
            for sprite in self.game.all_sprites:
                sprite.kill()
            if self.game.P2_Just_Shot:
                self.game.P1_Has_Ball = True
                self.game.P2_Just_Shot = False
            else:
                self.game.P2_Has_Ball = True
            time.sleep(1)
            #this clears and recreates the map with the player positions switched
            self.game.create_tilemap()

    def movement(self):
        if self.shot:
            if self.rect.y < 120:
                self.rect.y += 4
            else:
                self.done = True

        else:
            if self.miss_direction == 1:
                self.rect.x -= 8
                if self.rect.x < 400:
                    self.done = True
            if self.miss_direction == 2:
                self.rect.x += 8
                if self.rect.x > 950:
                    self.done = True
            if self.miss_direction == 3:
                self.rect.y += 7
                self.rect.x += 2
                if self.rect.y > 220:
                    self.done = True

    def shot_text(self):
        if self.shot:
            if self.text_rand == 1:
                self.game.screen.blit(self.text_make_1, (1280 // 2 - self.text_make_1.get_width() // 2, 768 // 2 - self.text_make_1.get_height() // 2))
            if self.text_rand == 2:
                self.game.screen.blit(self.text_make_2, (1280 // 2 - self.text_make_2.get_width() // 2, 768 // 2 - self.text_make_2.get_height() // 2))
            if self.text_rand == 3:
                self.game.screen.blit(self.text_make_3, (1280 // 2 - self.text_make_3.get_width() // 2, 768 // 2 - self.text_make_3.get_height() // 2))
        else:
            if self.text_rand == 1:
                self.game.screen.blit(self.text_miss_1, (1280 // 2 - self.text_miss_1.get_width() // 2, 768 // 2 - self.text_miss_1.get_height() // 2))
            if self.text_rand == 2:
                self.game.screen.blit(self.text_miss_2, (1280 // 2 - self.text_miss_2.get_width() // 2, 768 // 2 - self.text_miss_2.get_height() // 2))
            if self.text_rand == 3:
                self.game.screen.blit(self.text_miss_3, (1280 // 2 - self.text_miss_3.get_width() // 2, 768 // 2 - self.text_miss_3.get_height() // 2))


class menuButton:
    def __init__(self, x, y, width, height, fg, bg, content, fontsize):
        '''This button takes the x and y positions.
        It takes the width and height of the button.
        It takes the button color and the text color.
        It takes the text itself.
        It takes the fontsize of the text.'''
        self.font = pygame.font.Font('fonts/OpenSans-Bold.ttf', 32)

        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.content = content

        self.fg = fg
        self.bg = bg

        self.image = pygame.Surface((self.width, self.height))
        self.image.fill(self.bg)
        self.rect = self.image.get_rect()

        self.rect.x = self.x
        self.rect.y = self.y

        self.text = self.font.render(self.content, True, self.fg)
        self.text_rect = self.text.get_rect(center=(self.width / 2, self.height / 2))
        self.image.blit(self.text, self.text_rect)

    def is_pressed(self, pos, pressed):
        if self.rect.collidepoint(pos):
            if pressed[0]:
                return True
            return False
        return False


class selectButton:
    def __init__(self, x, y, width, height, image_path):
        '''This function takes in x and y positions of the button.
        It takes the width and height of the button.
        It takes the path for the image used.'''
        self.x = x
        self.y = y
        self.width = width
        self.height = height

        self.image = pygame.image.load(image_path)
        self.image = pygame.transform.scale(self.image, (self.width, self.height))

        self.rect = self.image.get_rect()
        self.rect.x = self.x
        self.rect.y = self.y

    def is_pressed(self, pos, pressed):
        if self.rect.collidepoint(pos) and pressed[0]:
            return True
        return False

