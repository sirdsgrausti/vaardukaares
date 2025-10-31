import pygame
import random
import math
from dodotdict import words

# this version contains a dev exit - limited dictionary and pre-determined letters so can think less while testing :-)

# base screen stuff and constants
pygame.init()
screen = pygame.display.set_mode((650, 600), pygame.RESIZABLE)
pygame.display.set_caption("VĀRDU KĀRES -- saliec burtus vārdos! (lieto tastatūru, vēl nav izdomāta spiežama poga)")
vkicon = pygame.image.load("vkicon.png")
pygame.display.set_icon(vkicon)

FONT = pygame.font.Font("albertusnovalight.otf", 50)

LETTERS = ["a", "e", "d", "o", "t", "i", "p"]
CENTER = random.choice(LETTERS)

# very sucky font fade thing for the "wrong answer option" === BROKEN!!!!!!!!!!
# def faded_text():
#     txt1 = FONT.render("nederēs", True, "coral4")
#     txt2 = FONT.render("nederēs", True, "coral3")
#     txt3 = FONT.render("nederēs", True, "coral2")
#     txt4 = FONT.render("nederēs", True, "coral1")
#     txt5 = FONT.render("nederēs", True, "lightgoldenrod")
#     FADE_TIME = pygame.USEREVENT + 2
#     pygame.time.set_timer(FADE_TIME, 2000)
#     screen.blit(txt1, (20, 500))
#     for event in pygame.event.get():
#         if event.type == FADE_TIME:
#             screen.blit(txt5, (20, 500))

# FADE_TIME = pygame.USEREVENT + 2
# showfade = False
# fadestart = 0

# def faded_text():
#     txt = FONT.render("nederēs", True, "coral4")
#     screen.blit(txt, (20, 500))


# what makes the (non-clickable) buttons appear
def draw_hexagon(x, y, size, color, text):
    points = [(x + size * math.cos(math.radians(60 * i)),
               y + size * math.sin(math.radians(60 * i))) for i in range(6)]
    pygame.draw.polygon(screen, color, points)
    displaytext = FONT.render(text.upper(), True, "coral4")  # i finally learned that UPPER makes things uppercase... stupid, stupid me!
    rect = displaytext.get_rect(center=(x, y))
    screen.blit(displaytext, rect)
    return pygame.Rect(rect)

# positions of the hexagons
center = (300, 300)
radius = 100
hex_positions = [
    (center[0] + radius * math.cos(math.radians(60 * i)),
     center[1] + radius * math.sin(math.radians(60 * i))) for i in range(6)
]
hex_positions.append(center)

running = True
word = ""
score = 0  # base settings
found = []

while running:
    screen.fill(("lightgoldenrod"))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                if len(word) >= 4 and all(c in LETTERS for c in word) and word in words:
                    if word not in found:
                        score += len(word)
                        found.append(word)
                        word = ""
                    else: # i broke this but then i fixed it. it is not optimal but what can you do about it
                        word = ""

                elif len(word) >= 4 and word not in words:
                    # showfade = True
                    # pygame.time.set_timer(FADE_TIME, 2000, True) # remnants of that STUPID code
                    word = ""
            elif event.key == pygame.K_BACKSPACE:
                word = word[:-1]
            else:
                word += event.unicode.lower() ## another new thing - i wanted it to not be case-sensitive, and so this makes all letters low

    for i, pos in enumerate(hex_positions):
        color = ("lightyellow")
        draw_hexagon(pos[0], pos[1], 40, color, LETTERS[i])

    text = FONT.render(word.upper(), True, "coral4")
    screen.blit(text, (250, 500))

    score_text = FONT.render(f"Tavs rezultāts: {score}", True, "coral4")
    screen.blit(score_text, (20, 20))

    pygame.display.flip()

pygame.quit()
