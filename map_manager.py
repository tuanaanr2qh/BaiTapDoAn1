from wall import Wall

class MapManager:

    def __init__(self):

        self.walls = []

        self.create_map()

    def create_map(self):

        self.walls.clear()

        positions = [

            (300,150),
            (350,150),
            (400,150),

            (600,200),
            (600,250),
            (600,300),

            (200,500),
            (250,500),
            (300,500),

            (700,450),
            (750,450),
            (800,450)

        ]

        for pos in positions:

            self.walls.append(
                Wall(
                    pos[0],
                    pos[1]
                )
            )

    def draw(self, screen):

        for wall in self.walls:

            wall.draw(screen)