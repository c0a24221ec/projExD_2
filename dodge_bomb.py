import os
import random
import sys
import pygame as pg
import time


WIDTH, HEIGHT = 1100, 650
DELTA={
    pg.K_UP:(0,-5),
    pg.K_DOWN:(0,+5),
    pg.K_LEFT:(-5,0),
    pg.K_RIGHT:(+5,0),
}
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def check_bound(rect: pg.Rect) -> tuple[bool,bool]:
    """
    引数：こうかとんRectか爆弾Rect
    戻り値:タプル(横方向判定,縦方向判定)
    画面内ならTrue,画面外ならFalse
    """
    yoko, tate = True, True
    if rect.left < 0 or WIDTH < rect.right: #横方向判定
        yoko= False
    if rect.top < 0 or HEIGHT < rect.bottom: #縦方向判定
        tate= False 
    return yoko , tate



def gameover(screen:pg.surface) -> None:
     """
     引数:screen
     こうかとんが爆弾とぶつかったらGame Overの画面が表示される
     """
     gameover_surface= pg.Surface((WIDTH,HEIGHT))
     pg.draw.rect(gameover_surface,(0,0,0),(0,0,WIDTH,HEIGHT))
     gameover_surface.set_alpha(200)
     fonto = pg.font.Font(None,80)
     txt = fonto.render("Game Over",True,(255,255,255))
     kk_cryimg = pg.transform.rotozoom(pg.image.load("fig/8.png"), 0, 0.8)
     kk_cryrct= kk_cryimg.get_rect()
     kk_cryrct.center = WIDTH/2-180, HEIGHT/2 
     kk_cryrct2 = kk_cryimg.get_rect()
     kk_cryrct2.center = WIDTH/2+180,HEIGHT/2
     txt_rct = txt.get_rect()
     txt_rct.center =WIDTH/2, HEIGHT/2
     gameover_surface.blit(kk_cryimg,kk_cryrct)
     gameover_surface.blit(kk_cryimg,kk_cryrct2)
     gameover_surface.blit(txt,txt_rct)
     screen.blit(gameover_surface,(0,0))
     pg.display.update()
     time.sleep(5)


def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
    """
    引数: 爆弾Surfaceのリストと加速度のリスト
    戻り値: タプルbb_imgsとbb_accsを返す
    時間とともに爆弾が拡大、加速する関数
    """
    bb_imgs = []
    for r in range(1,11):
        bb_img = pg.Surface((20*r, 20*r))
        pg.draw.circle(bb_img,(255,0,0),(10*r,10*r),10*r)
        bb_imgs.append(bb_img)  
        bb_accs =[a for a in range(1,11)]
    return bb_imgs, bb_accs


def get_kk_imgs() -> dict[tuple[int, int], pg.Surface]:
    """
    """
    kk_baseimg = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_dict = {
        (0 , -5): pg.transform.rotozoom(kk_baseimg,90,0.9),
        (+5, -5): pg.transform.rotozoom(kk_baseimg,45,0.9),
        (+5, 0): pg.transform.rotozoom(kk_baseimg,0,0.9),
        (+5 , +5):pg.transform.rotozoom(kk_baseimg,-45,0.9),
        (0 , +5): pg.transform.rotozoom(kk_baseimg,0,0.9),
        (-5, +5): pg.transform.rotozoom(kk_baseimg,45,0),
        (-5, 0): pg.transform.rotozoom(kk_baseimg,0,0.9),
        (-5 , -5): pg.transform.rotozoom(kk_baseimg,-45,0.9)}
    return kk_dict


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200
    clock = pg.time.Clock()
    tmr = 0
    bb_img = pg.Surface((20,20))
    pg.draw.circle(bb_img,(255,0,0),(10,10),10)#半径
    bb_img.set_colorkey((0,0,0))
    bb_rct = bb_img.get_rect() #爆弾rect
    bb_rct.center = random.randint(0,WIDTH),random.randint(0,HEIGHT)
    vx,vy = +5,+5
    bb_imgs, bb_accs = init_bb_imgs() #init_bb_img関数を呼び出す
    kk_imgs = get_kk_imgs()
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
            
        if kk_rct.colliderect(bb_rct): #こうかとんと爆弾が衝突したら
            gameover(screen)
            print("GAMEOVER")
            return
        screen.blit(bg_img, [0, 0]) 

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]
        # if key_lst[pg.K_UP]:
        #     sum_mv[1] -= 5
        # if key_lst[pg.K_DOWN]:
        #     sum_mv[1] += 5
        # if key_lst[pg.K_LEFT]:
        #     sum_mv[0] -= 5
        # if key_lst[pg.K_RIGHT]:
        #     sum_mv[0] += 5
        for key, mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0]+=mv[0]
                sum_mv[1]+=mv[1]
        kk_rct.move_ip(sum_mv)
        if check_bound(kk_rct) != (True,True): #画面外なら
            kk_rct.move_ip(-sum_mv[0],-sum_mv[1]) #移動をなかったことにする
        bb_img.set_colorkey((0,0,0))
        avx = vx*bb_accs[min(tmr//500,9)]
        avy = vy*bb_accs[min(tmr//500,9)]
        bb_img =bb_imgs[min(tmr//500,9)]
        bb_rct.width =bb_img.get_rect().width
        bb_rct.move_ip(avx,avy)
        screen.blit(kk_img, kk_rct)
        yoko,tate = check_bound(bb_rct)
        if not yoko:#横方向にはみ出ていたら
            vx*=-1
        if not tate:#縦方向ではみ出ていたら
            vy*=-1
        screen.blit(bb_img,bb_rct)
        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
