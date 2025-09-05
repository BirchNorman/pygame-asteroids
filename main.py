import pygame
import sys

from constants import *
from player import *
from asteroidfield import *
from circleshape import *
from asteroidfield import AsteroidField
from shot import Shot

def main():
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()

	print(f"Starting Asteroids!")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")

	x = SCREEN_WIDTH / 2
	y = SCREEN_HEIGHT / 2
	
	updatables = pygame.sprite.Group()
	drawables = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	Player.containers = (updatables, drawables)
	Asteroid.containers = (asteroids, updatables, drawables)
	AsteroidField.containers = (updatables,)
	Shot.containers = (shots, updatables, drawables)

	player = Player(x, y)
	asteroidfield = AsteroidField()	

	dt = 0

	while True:
		for event in pygame.event.get():
	    		if event.type == pygame.QUIT:
        			return
	
		updatables.update(dt)
		
		for asteroid in asteroids:
			if asteroid.check_for_collisions(player):
				print("Game over!")
				sys.exit()
		for asteroid in asteroids:
			for shot in shots:
				if asteroid.check_for_collisions(shot):
					shot.kill()
					asteroid.split()

		screen.fill("black")

		for drawable in drawables:
			drawable.draw(screen)			
		
		pygame.display.flip()
		
		dt = clock.tick(60)/1000

if __name__ == "__main__":
    main()
