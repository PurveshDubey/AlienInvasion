class Settings():
    """ A class to store all game settings """

    def __init__(self):
        #screen settings
        self.screen_width = 800
        self.screen_height = 500
        self.bg_color = (240,240,240)

        #ship settings
        self.ship_speed_factor = 1.5;