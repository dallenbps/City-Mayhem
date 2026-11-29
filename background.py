# import libraries
import pygame

# define variables
TS = 8
WIDTH = (80*TS)
HEIGHT = (80*TS)
SIZE = (WIDTH, HEIGHT)

class Background():
    def __init__(self):
        self.TS = 8
        self.WIDTH = (80*self.TS)
        self.HEIGHT = (80*self.TS)
        self.SIZE = (self.WIDTH, self.HEIGHT)
        # define filepaths
            # road file paths
        rm_fp = r"City\Tiles\tile_0289.png"
        rl_fp = r"City\Tiles\tile_0288.png"
        rr_fp = r"City\Tiles\tile_0290.png"
        rd_fp = r"City\Tiles\tile_0313.png"
        ru_fp = r"City\Tiles\tile_0265.png"
        rtrc_fp = r"City\Tiles\tile_0291.png"
        rtlc_fp = r"City\Tiles\tile_0292.png"
        rblc_fp = r"City\Tiles\tile_0268.png"
        rbrc_fp = r"City\Tiles\tile_0267.png"
            # water file paths
        w_fp = r"City\Tiles\tile_0001.png"
        wl_fp = r"City\Tiles\tile_0038.png"
        wr_fp = r"City\Tiles\tile_0040.png"
        wd_fp = r"City\Tiles\tile_0063.png"
        wu_fp = r"City\Tiles\tile_0015.png"
        wtrc_fp = r"City\Tiles\tile_0016.png"
        wtlc_fp = r"City\Tiles\tile_0014.png"
        wblc_fp = r"City\Tiles\tile_0062.png"
        wbrc_fp = r"City\Tiles\tile_0064.png"        
        # load images
            # load roads
        rm = pygame.image.load(rm_fp)
        rl = pygame.image.load(rl_fp)
        rr = pygame.image.load(rr_fp)
        rd = pygame.image.load(rd_fp)
        ru = pygame.image.load(ru_fp)
        rtrc = pygame.image.load(rtrc_fp)
        rtlc = pygame.image.load(rtlc_fp)
        rblc = pygame.image.load(rblc_fp)
        rbrc = pygame.image.load(rbrc_fp)
        
            #load water
        wm = pygame.image.load(w_fp)
        wl = pygame.image.load(wl_fp)
        wr = pygame.image.load(wr_fp)
        wd = pygame.image.load(wd_fp)
        wu = pygame.image.load(wu_fp)
        wtrc = pygame.image.load(wtrc_fp)
        wtlc = pygame.image.load(wtlc_fp)
        wblc = pygame.image.load(wblc_fp)
        wbrc = pygame.image.load(wbrc_fp)
        
        # create tiles (10TS*10TS) 1 - 16
        self.tile_matrix = [
            [wm, wm, wr, rl, rm, rm, rr, wl, wm, wm],
            [wm, wm, wr, rl, rm, rm, rr, wl, wm, wm],
            [wd, wd, wbrc, rl, rm, rm, rr, wblc, wd, wd],
            [ru, ru, ru, rtlc, rm, rm, rtrc, ru, ru, ru],
            [rm, rm, rm, rm, rm, rm, rm, rm, rm, rm, rm],
            [rm, rm, rm, rm, rm, rm, rm, rm, rm, rm, rm],
            [rd, rd, rd, rblc, rm, rm, rbrc, rd, rd, rd],
            [wu, wu, wtrc, rl, rm, rm, rr, wtlc, wu, wu],
            [wm, wm, wr, rl, rm, rm, rr, wl, wm, wm],
            [wm, wm, wr, rl, rm, rm, rr, wl, wm, wm]           
            ]
        
        self.tile_surface = pygame.Surface((80,80))
        a = -1
        for y in self.tile_matrix:
            a += 1
            b = -1
            for x in y:
                b+=1
                self.tile_surface.blit(x, (b*8,a*8))
                
        self.bg_surface = pygame.Surface((800,800))
        for y in range(10):
            for x in range(10):
                self.bg_surface.blit(self.tile_surface, (x*80,y*80))
                
    def get_bg(self, screen):
                
        screen.blit(self.bg_surface, (0,0))
        #screen.blit
