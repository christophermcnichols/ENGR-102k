# By submitting this assignment, I agree to the following:
#   "Aggies do not lie, cheat, or steal, or tolerate those who do."
#   "I have not given or received any unauthorized aid on this assignment."
#
# Names:        Chris McNichols
#               Alejandro Tirado
#               Daniel Wen
#               Rishee Shah
# Section:      ELMS 509
# Assignment:   13 LAB: Fun Game
# Date:         3 December 2023


import sys
import pygame
from sprite_objects import *
import turtle

tilemap = [
    '.....1........1....H.....1........1.....',
    '.....1........1..........1........1.....',
    '.....1........1..........1........1.....',
    '.....1........1..........1........1.....',
    '.....1........1..........1........1.....',
    '.....1........1..........1........1.....',
    '.....1........1..........1........1.....',
    '.....1........1..........1........1.....',
    '.....1........1..........1........1.....',
    '......1.......1..........1.......1......',
    '......1.......1..........1.......1......',
    '......1.......1..........1.......1......',
    '.......1......111111111111......1.......',
    '.......1......1..........1......1.......',
    '.......1.......1..p.....1.......1.......',
    '........1......1........1......1........',
    '........1......1........1......1........',
    '.........1......1......1......1.........',
    '..........1.....1......1.....1..........',
    '...........11....1P...1....11...........',
    '.............11...1..1....11............',
    '...............11111111111..............',
    '....................................S...',
    '........................................'

]


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 768))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font('fonts/OpenSans-Bold.ttf', 32)
        self.running = True
        self.select_background = pygame.image.load('./Title/Character_Select.png')
        self.intro_background = pygame.image.load('./Title/Intro_Screen.png')
        self.P1_Has_Ball = True
        self.P2_Has_Ball = False
        self.P2_Just_Shot = False
        self.p1 = ''
        self.p2 = ''
        self.score_1 = 0
        self.score_2 = 0

        self.alejandro = False
        self.daniel = False
        self.rishee = False
        self.chris = False

        self.p1_turn = True
        self.p2_turn = False
        self.off = True
        self.p1_selected = False

    def new(self):
        self.playing = True
        self.all_sprites = pygame.sprite.LayeredUpdates()
        self.ball = pygame.sprite.LayeredUpdates()
        self.blocks = pygame.sprite.LayeredUpdates()
        self.create_tilemap()

    def create_tilemap(self):
        for i, row in enumerate(tilemap):
            for j, column in enumerate(row):
                if column == ".":
                    Court_1(self, j, i)
                if column == "1":
                    Court_2(self, j, i)
                if column == "P":
                    if self.P1_Has_Ball:
                        Player_1(self, j, i)
                    else:
                        Player_2(self, j, i)
                    Court_1(self, j, i)
                if column == "p":
                    if self.P1_Has_Ball:
                        Player_2(self, j, i)
                    else:
                        Player_1(self, j, i)
                    Court_1(self, j, i)
                if column == "H":
                    hoop(self, j, i)
                    Court_1(self, j, i)
                if column == "S":
                    Court_1(self, j, i)


    def events(self):

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.playing = False
                self.running = False

    def update(self):
        self.all_sprites.update()

    def draw(self):

        self.screen.fill((150,150,150))
        self.all_sprites.draw(self.screen)
        self.clock.tick(60)
        pygame.display.update()

    def intro_screen(self):
        '''This is the game start screen. It displays the text ENGR 102k (haha funny because its like 2k but 102 anways ill stop)
        It also has a play button to start the game.'''
        intro = True

        play_button = menuButton(580, 500, 100, 50, (255, 255, 255), (0, 0, 0), 'Play', 32)

        while intro:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    intro = False
                    self.running = False
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            if play_button.is_pressed(mouse_pos, mouse_pressed):
                intro = False
            self.screen.blit(self.intro_background, (0, 0))
            self.screen.blit(play_button.image, play_button.rect)
            self.clock.tick(60)
            pygame.display.update()
    def intro_screen_2(self):
        '''This is the function for the character select screen. The only argument is self so it can reach the other functions of the game.'''
        intro = True
        # alejandro_select = menuButton(110, 174, 196, 196, (255, 255, 255), (0, 0, 0), '', 32)
        # Example usage
        alejandro_select = selectButton(110, 174, 196, 196, './Headshots/Alex-headshot.png')
        daniel_select = selectButton(356, 174, 196, 196, './Headshots/Daniel-headshot.png')
        rishee_select = selectButton(110, 476, 196, 196, './Headshots/Rishee-headshot.png')
        chris_select = selectButton(356, 476, 196, 196, './Headshots/Chris-headshot.png')

        alejandro_stats = selectButton(708, 90, 196, 196, './Headshots/Alex-headshot.png')
        daniel_stats = selectButton(708, 90, 196, 196, './Headshots/Daniel-headshot.png')
        rishee_stats = selectButton(708, 90, 196, 196, './Headshots/Rishee-headshot.png')
        chris_stats = selectButton(708, 90, 196, 196, './Headshots/Chris-headshot.png')

        alejandro_stats2 = selectButton(708, 482, 196, 196, './Headshots/Alex-headshot.png')
        daniel_stats2 = selectButton(708, 482, 196, 196, './Headshots/Daniel-headshot.png')
        rishee_stats2 = selectButton(708, 482, 196, 196, './Headshots/Rishee-headshot.png')
        chris_stats2 = selectButton(708, 482, 196, 196, './Headshots/Chris-headshot.png')

        play_button = menuButton(1160, 368, 100, 50, (255, 255, 255), (0, 0, 0), 'Play',
                                 32)  # actual play button to start game

        while intro:

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    intro = False
                    self.running = False
            mouse_pos = pygame.mouse.get_pos()
            mouse_pressed = pygame.mouse.get_pressed()

            if play_button.is_pressed(mouse_pos, mouse_pressed):
                intro = False
                print("Play button pressed")
            self.screen.blit(self.select_background, (0, 0))
            self.screen.blit(alejandro_select.image, alejandro_select.rect)
            self.screen.blit(daniel_select.image, daniel_select.rect)
            self.screen.blit(rishee_select.image, rishee_select.rect)
            self.screen.blit(chris_select.image, chris_select.rect)
            self.screen.blit(play_button.image, play_button.rect)
            self.clock.tick(60)

            if alejandro_select.is_pressed(mouse_pos, mouse_pressed):
                intro = True
                self.alejandro = True
                self.p1_turn = False
                self.p2_turn = True
                if not self.p1_selected:
                    self.p1 = 'Alex'
                    self.p1_selected = True
                else:
                    self.p2 = 'Alex'


            if daniel_select.is_pressed(mouse_pos, mouse_pressed):
                intro = True
                self.p2_turn = True
                self.p1_turn = True
                self.daniel = True
                if not self.p1_selected:
                    self.p1 = 'Daniel'
                    self.p1_selected = True
                else:
                    self.p2 = 'Daniel'


            if rishee_select.is_pressed(mouse_pos, mouse_pressed):
                intro = True
                self.p2_turn = True
                self.p1_turn = False
                self.rishee = True
                if not self.p1_selected:
                    self.p1 = 'Rishee'
                    self.p1_selected = True
                else:
                    self.p2 = 'Rishee'


            if chris_select.is_pressed(mouse_pos, mouse_pressed):
                intro = True
                self.p2_turn = True
                self.p1_turn = False
                self.chris = True

                if not self.p1_selected:
                    self.p1 = 'Chris'
                    self.p1_selected = True
                else:
                    self.p2 = 'Chris'


            if self.p1 == 'Alex':
                if self.off:
                    self.screen.blit(alejandro_stats.image, alejandro_stats.rect)

            if self.p1 == 'Chris':
                if self.off:
                    self.screen.blit(chris_stats.image, chris_stats.rect)

            if self.p1 == 'Daniel':
                if self.off:
                    self.screen.blit(daniel_stats.image, daniel_stats.rect)


            if self.p1 == 'Rishee':
                if self.off:
                    self.screen.blit(rishee_stats.image, rishee_stats.rect)


            if self.p2 == 'Alex':
                if self.p2_turn:
                    self.screen.blit(alejandro_stats2.image, alejandro_stats2.rect)

            if self.p2 == 'Chris':
                if self.p2_turn:
                    self.screen.blit(chris_stats2.image, chris_stats2.rect)

            if self.p2 == 'Daniel':
                if self.p2_turn:
                    self.screen.blit(daniel_stats2.image, daniel_stats2.rect)


            if self.p2 == 'Rishee':
                if self.p2_turn:
                    self.screen.blit(rishee_stats2.image, rishee_stats2.rect)

            pygame.display.update()

    def main(self):
        while self.playing:
            self.events()
            self.update()
            self.draw()
            Scoreboard(self)

g = Game()
g.intro_screen()
if g.running:  # Add a check to see if the intro screen is still running
    g.intro_screen_2()
    if g.running:  # Add a check to see if the second intro screen is still running
        g.new()
        while g.running:
            g.main()

pygame.quit()
sys.exit()