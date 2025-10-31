import pygame
import random
import math
from stolendict import words

# since the dictionary is stolen from a Latvian Wordle clone, it only supports 5-letter words. 
# where do I get more words???
# doesn't seem to be beatable with random letters....

pygame.init()
screen = pygame.display.set_mode((600, 600))
pygame.display.set_caption("VĀRDU KĀRES")

FONT = pygame.font.Font("albertusnovalight.otf", 50)

LETTERS = random.sample("aābcčdeēfgģhiījkķlļmnņoprsštuūvzž", 5)
CENTER = random.choice(LETTERS)

def draw_hexagon(x, y, size, color, text):
    points = [(x + size * math.cos(math.radians(60 * i)),
               y + size * math.sin(math.radians(60 * i))) for i in range(6)]
    pygame.draw.polygon(screen, color, points)
    txt = FONT.render(text.upper(), True, (0, 0, 0))
    rect = txt.get_rect(center=(x, y))
    screen.blit(txt, rect)
    return pygame.Rect(rect)

# positions of the hexagons, sadly, only five :-(
center = (300, 300)
radius = 100
hex_positions = [
    (center[0] + radius * math.cos(math.radians(60 * i)),
     center[1] + radius * math.sin(math.radians(60 * i))) for i in range(4)
]
hex_positions.append(center)

running = True
word = ""
score = 0
found = []

while running:
    screen.fill((255, 255, 240))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if len(word) >= 4 and CENTER in word and all(c in LETTERS for c in word) and word in words:
                    if word not in found:
                        found.append(word)
                        score += len(word)
                word = ""
            elif event.key == pygame.K_BACKSPACE:
                word = word[:-1]
            else:
                word += event.unicode.lower()

    for i, pos in enumerate(hex_positions):
        color = (255, 255, 150)
        draw_hexagon(pos[0], pos[1], 40, color, LETTERS[i])

    text = FONT.render(word.upper(), True, (0, 0, 0))
    screen.blit(text, (250, 500))

    score_text = FONT.render(f"Tavs rezultāts: {score}", True, (0, 0, 0))
    screen.blit(score_text, (20, 20))

    pygame.display.flip()

pygame.quit()
