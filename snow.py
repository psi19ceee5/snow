#!/usr/bin/env python3

import sys
import shutil
import numpy as np
np.set_printoptions(threshold=sys.maxsize)
import random as rnd
import time
import abc
from abc import ABC, abstractmethod


def get_random_result(density: float) :
    return rnd.random() < density


class field :
    @abstractmethod
    def __init__(self) :
        self._field = np.empty(shape=(self.nrow, self.ncol), dtype=object)
        self._field.fill(" ")
        self._pos = np.array([0,0])

    def x(self) :
        return self._pos[0]

    def y(self) :
        return self._pos[1]

    def get_field(self) :
        return self._field


class snowflake(field) :
    ncol = 1
    nrow = 1
    character = '❄'

    def __init__(self, x, y) :
        super().__init__()
        self.melted = False
        self._pos = np.array([x, y])

    def fall(self, ymax) :
        self._pos += np.array([0, 1])
        if self._pos[1] + 1 > ymax :
            self.melted = True


class present(field) :
    ncol = 1
    nrow = 1
    character = '☐'

    def __init__(self, santa, diff) :
        super().__init__()
        self.delivered = False
        x = santa.x() + santa.hand[0] + diff
        y = santa.y() + santa.hand[1]
        self._pos = np.array([x, y])

    def fall(self, ymax) :
        self._pos += np.array([0, 1])
        if self._pos[1] + 1 > ymax :
            self.delivered = True


class house(field) :
    ncol = 12
    nrow = 5
    chimney = np.array([3, 2])

    _row1 = "   /        "
    _row2 = "  ((        "
    _row3 = " .-#------. "
    _row4 = "/__________\\"
    _row5 = "_| []  []_|_"

    def __init__(self, x, y) :
        super().__init__()
        self._pos = np.array([x, y])

        self._field[0,:] = np.array(list(self._row1))
        self._field[1,:] = np.array(list(self._row2))
        self._field[2,:] = np.array(list(self._row3))
        self._field[3,:] = np.array(list(self._row4))
        self._field[4,:] = np.array(list(self._row5))


class tree(field) :
    ncol = 5
    nrow = 4

    _row1 = " \ / "
    _row2 = "- * -"
    _row3 = " /|\ "
    _row4 = "//|\\\\"

    def __init__(self, x, y) :
        super().__init__()
        self._pos = np.array([x, y])

        self._field[0,:] = np.array(list(self._row1))
        self._field[1,:] = np.array(list(self._row2))
        self._field[2,:] = np.array(list(self._row3))
        self._field[3,:] = np.array(list(self._row4))


class snowman(field):
    ncol = 7
    nrow = 5
    
    _row1 = "   _   "
    _row2 = " _|-|_ "
    _row3 = "  (\")  "
    _row4 = "--(_)--"
    _row5 = " (___) "

    def __init__(self, x, y) :
        super().__init__()
        self._pos = np.array([x, y])

        self._field[0,:] = np.array(list(self._row1))
        self._field[1,:] = np.array(list(self._row2))
        self._field[2,:] = np.array(list(self._row3))
        self._field[3,:] = np.array(list(self._row4))
        self._field[4,:] = np.array(list(self._row5))


class santa(field) :
    ncol = 42
    nrow = 4
    speed = -3
    hand = np.array([33, 2])
    nose = np.array([0, 2])

    _row1 = "                                   _ ,.W, "
    _row2 = " \)      \)      \)      \)       {\\'* , ;"
    _row3 = "c(/'--,  (/'--,  (/'--,  (/'--,  c_)(___,'"
    _row4_0 = "  <| |\   /| <|   <\ /|   <| |\ (_\____/__"
    _row4_1 = "  /| <|   <\ /|   /| <|   /| <\ (_\____/__"

    def __init__(self, x, y) :
        super().__init__()
        self._pos = np.array([x,y])
        self._stance = 0
        self.vanished = False

        self._field[0,:] = np.array(list(self._row1))
        self._field[1,:] = np.array(list(self._row2))
        self._field[2,:] = np.array(list(self._row3))
        self._field[3,:] = np.array(list(self._row4_0))

    def move(self) :
        self._pos[0] += self.speed
        self._stance = (self._stance+1) % 2

        if self._stance == 0 :
            self._field[3,:] = np.array(list(self._row4_0))
        if self._stance == 1:
            self._field[3,:] = np.array(list(self._row4_1))

    def check_vanished(self, parentfield) :
        if self._pos[0] <= -self.ncol :
            self.vanished = True


class shootingstar(field) :
    ncol = 27
    nrow = 7
    speed = 4
    center = np.array([19, 3])

    _row1_0 = "            *    .      .  "
    _row2_0 = "      *          . '       "
    _row3_0 = "     * .  *   *   \\|/      "
    _row4_0 = "  * .  *  . ------>*<--   ."
    _row5_0 = "*  *.  .   *       |\\      "
    _row6_0 = "        *    .   ' |     * "
    _row7_0 = "                           "

    _row1_1 = "        *        .     .   "
    _row2_1 = "            *      | .     "
    _row3_1 = "     *   *    *   \\|       "
    _row4_1 = "* * .   * .   ---->*<-- .  "
    _row5_1 = "   *  .  *   *    /|\\      "
    _row6_1 = "          * .      . '  *  "
    _row7_1 = "                 *         "

    def __init__(self, x, y) :
        super().__init__()
        self._pos = np.array([x,y])
        self._stance = 0
        self.vanished = False
        
        self._set_stance1()

    def move(self) :
        self._pos[0] += self.speed
        self._stance = (self._stance+1) % 2

        if self._stance == 0 :
            self._set_stance1()
        if self._stance == 1:
            self._set_stance2()

    def check_vanished(self, parentfield) :
        if self._pos[0] >= parentfield.ncol :
            self.vanished = True

    def _set_stance1(self) :
        self._field[0,:] = np.array(list(self._row1_0))
        self._field[1,:] = np.array(list(self._row2_0))
        self._field[2,:] = np.array(list(self._row3_0))
        self._field[3,:] = np.array(list(self._row4_0))
        self._field[4,:] = np.array(list(self._row5_0))
        self._field[5,:] = np.array(list(self._row6_0))
        self._field[6,:] = np.array(list(self._row7_0))

    def _set_stance2(self) :
        self._field[0,:] = np.array(list(self._row1_1))
        self._field[1,:] = np.array(list(self._row2_1))
        self._field[2,:] = np.array(list(self._row3_1))
        self._field[3,:] = np.array(list(self._row4_1))
        self._field[4,:] = np.array(list(self._row5_1))
        self._field[5,:] = np.array(list(self._row6_1))
        self._field[6,:] = np.array(list(self._row7_1))


class explosion(field) :
    ncol = 14
    nrow = 7
    vanished = False
    center = np.array([7, 3])

    _row1_0 = "              "
    _row2_0 = "              "
    _row3_0 = "      \|/     "
    _row4_0 = "     -> <-    "
    _row5_0 = "      /|\     "
    _row6_0 = "              "
    _row7_0 = "              "

    _row1_1 = "              "
    _row2_1 = "   . \ | / .  "
    _row3_1 = "    ` \ / ´   "
    _row4_1 = "   -       -  "
    _row5_1 = "    ´ / \ `   "
    _row6_1 = "  ´  / | \  ` "
    _row7_1 = "              "

    _row1_2 = "    \     /   "
    _row2_2 = "   .       .  "
    _row3_2 = "              "
    _row4_2 = "--          --"
    _row5_2 = "              "
    _row6_2 = "  ´         ` "
    _row7_2 = "    /     \   "

    def __init__(self, shootingstar) :
        super().__init__()
        x = shootingstar.x() + (shootingstar.center[0] - self.center[0])
        y = shootingstar.y() + (shootingstar.center[1] - self.center[1])
        self._pos = np.array([x, y])
        self._stance = 0

    def move(self) :
        self._stance += 1

        if self._stance == 1 :
            self._set_stance1()
        if self._stance == 2 :
            self._pos[0] += shootingstar.speed
            self._set_stance2()
        if self._stance == 3 :
            self._pos[0] += shootingstar.speed
            self._set_stance3()

    def check_vanished(self, parentfield) :
        if self._stance > 3 :
            self.vanished = True

    def _set_stance1(self) :
        self._field[0,:] = np.array(list(self._row1_0))
        self._field[1,:] = np.array(list(self._row2_0))
        self._field[2,:] = np.array(list(self._row3_0))
        self._field[3,:] = np.array(list(self._row4_0))
        self._field[4,:] = np.array(list(self._row5_0))
        self._field[5,:] = np.array(list(self._row6_0))
        self._field[6,:] = np.array(list(self._row7_0))

    def _set_stance2(self) :
        self._field[0,:] = np.array(list(self._row1_1))
        self._field[1,:] = np.array(list(self._row2_1))
        self._field[2,:] = np.array(list(self._row3_1))
        self._field[3,:] = np.array(list(self._row4_1))
        self._field[4,:] = np.array(list(self._row5_1))
        self._field[5,:] = np.array(list(self._row6_1))
        self._field[6,:] = np.array(list(self._row7_1))

    def _set_stance3(self) :
        self._field[0,:] = np.array(list(self._row1_2))
        self._field[1,:] = np.array(list(self._row2_2))
        self._field[2,:] = np.array(list(self._row3_2))
        self._field[3,:] = np.array(list(self._row4_2))
        self._field[4,:] = np.array(list(self._row5_2))
        self._field[5,:] = np.array(list(self._row6_2))
        self._field[6,:] = np.array(list(self._row7_2))


class laser(field) :
    nrow = 1
    ncol = 0
    speed = 15
    triggerdist = 60
    hit = False

    def __init__(self, santa) :
        super().__init__()
        xstart = santa.x() - self.ncol
        ystart = santa.y() + 2
        self._pos = np.array([xstart, ystart])

        self.draw_beam()

    def update(self, santa, shootingstar) :
        self.ncol += self.speed

        maxlen = santa.x() + santa.nose[0] - shootingstar.x() - shootingstar.center[0]
        if self.ncol >= maxlen :
            self.ncol = max(maxlen, 0)
            self.hit = True

        self.__init__(santa)
        self.draw_beam()

    def draw_beam(self) :
        row = ""
        for i in range(self.ncol) :
            row += "-"
        self._field[0,:] = np.array(list(row))


class snowfield(field) :
    ncol, nrow = shutil.get_terminal_size((50,20))
    nrow -= 2
    snow_density = 0.01
    santa_prob = 0.02
    shootingstar_prob = 0.02
    house_density = 0.05
    tree_density = 0.03
    snowman_density = 0.02

    def __init__(self) :
        self._snowflakes = []
        self._santa = []
        self._presents = []
        self._shootingstar = []
        self._laser = []
        self._explosion = []
        self._houses = []
        self._trees = []
        self._snowmen = []
        super().__init__()

        for row in range(self.nrow - 1) :
            for col in range(self.ncol) :
                if get_random_result(self.snow_density) :
                    self._field[row][col] = snowflake.character
                    self._snowflakes.append(snowflake(col, row))
        for col in range(self.ncol) :
            self._field[self.nrow - 1][col] = '_'
        for col in range(self.ncol - house.ncol) :
            if get_random_result(self.house_density) :
                if not self._cell_is_occupied(self.nrow-2, col) :
                    self._houses.append(house(col, self.nrow-house.nrow))
        for hou in self._houses :
            self._draw_object(hou)
        for col in range(self.ncol - tree.ncol) :
            if get_random_result(self.tree_density) :
                if not self._cell_is_occupied(self.nrow-2, col) and not self._cell_is_occupied(self.nrow-2, col+tree.ncol) :
                    self._trees.append(tree(col, self.nrow-tree.nrow))
        for tre in self._trees :
            self._draw_object(tre)
        for col in range(self.ncol - snowman.ncol) :
            if get_random_result(self.snowman_density) :
                if not self._cell_is_occupied(self.nrow-2, col) and not self._cell_is_occupied(self.nrow-2, col+snowman.ncol) :
                    self._snowmen.append(snowman(col, self.nrow-snowman.nrow))
        for sno in self._snowmen :
            self._draw_object(sno)

    def let_it_snow(self) :
        nrow_sky = self.nrow - 1

        # shooting star crosses
        self._move_obj(self._shootingstar)

        # santa rides along
        self._move_obj(self._santa)

        # santa drops a present
        for san in self._santa :
            handpos = san.x() + santa.hand[0]
            for hou in self._houses :
                chimneypos = hou.x() + house.chimney[0]
                diff = chimneypos - handpos
                if diff < abs(santa.speed) and diff >= 0 :
                    self._presents.append(present(san, diff))

        # shooting star on collision course with santa?
        if self._check_collision_course() :
            self._fire_laser()

        # shooting star explodes
        self._move_obj(self._explosion)

        # erase trails of moving objects
        for row in range(nrow_sky) :
            for col in range(self.ncol) :
                if not self._cell_is_occupied(row, col) :
                    self._field[row][col] = ' '

        # snow falls and old snow melds
        for flake in self._snowflakes :
            flake.fall(nrow_sky)
            if flake.melted :
                self._snowflakes.remove(flake)
            else :
                if not self._cell_is_occupied(flake.y(), flake.x()) :
                    self._field[flake.y(), flake.x()] = snowflake.character

        # presents fall until they are delivered
        for pres in self._presents :
            pres.fall(nrow_sky)
            if pres.delivered :
                self._presents.remove(pres)
            else :
                if not self._occupied_by_object(pres.x(), pres.y(), self._houses) :
                    self._field[pres.y(), pres.x()] = present.character

        # make some fresh snow
        for col in range(self.ncol) :
            if get_random_result(self.snow_density) :
                self._field[0][col] = snowflake.character
                self._snowflakes.append(snowflake(col, 0))

        # ask if santa wants to come
        if len(self._santa) == 0 and get_random_result(self.santa_prob) :
            if self.nrow < santa.nrow + 7 or self.ncol < santa.ncol + 8 :
                pass
            y_start = rnd.randint(1, self.nrow - (santa.nrow + 6))
            self._santa.append(santa(self.ncol, y_start))

        # is there a shooting star?
        if len(self._shootingstar) == 0 and get_random_result(self.shootingstar_prob) :
            if self.nrow < shootingstar.nrow + 7 or self.ncol < shootingstar.ncol + 8 :
                pass
            y_start = rnd.randint(1, self.nrow - (shootingstar.nrow + 6))
            self._shootingstar.append(shootingstar(-shootingstar.ncol, y_start))

    def _cell_is_occupied(self, y, x) :
        if y == self.nrow-1 :
            return True

        if self._occupied_by_object(x, y, self._santa) or \
            self._occupied_by_object(x, y, self._shootingstar) or \
            self._occupied_by_object(x, y, self._laser) or \
            self._occupied_by_object(x, y, self._explosion) or \
            self._occupied_by_object(x, y, self._trees) or \
            self._occupied_by_object(x, y, self._snowmen) :
            return True

        for hou in self._houses :
            if x >= hou.x() and x < hou.x() + hou.ncol and y >= hou.y() and y < hou.y() + hou.nrow :
                return hou.get_field()[y-hou.y()][x-hou.x()] != ' '

        return False

    def _occupied_by_object(self, x, y, objects):
        for obj in objects :
            if x >= obj.x() and x < obj.x() + obj.ncol and y >= obj.y() and y < obj.y() + obj.nrow :
                return True
        return False

    def _move_obj(self, objects) :
        for obj in objects :
            obj.move()
            self._check_vanished(obj)

            if obj.vanished :
                objects.remove(obj)
            else :
                self._draw_object(obj)

    def _draw_object(self, object) :
        objfield = object.get_field()
        rows, cols = np.shape(objfield)
        for col in range(cols) :
            for row in range(rows) :
                col_ = object.x() + col
                row_ = object.y() + row
                if col_ < len(self._field[0,:]) and col_ >= 0 and row_ < len(self._field[:,0]) and row_ >= 0 :
                    self._field[row_][col_] = objfield[row][col]


    def _check_vanished(self, object) :
        object.check_vanished(self)

    def _check_collision_course(self) :
        for san in self._santa :
            for sho in self._shootingstar :
                if san.y() + san.nose[1] - sho.y() - sho.center[1] < 2 and \
                   san.y() + san.nose[1] - sho.y() - sho.center[1] > -2 and \
                   san.x() - sho.x() - sho.ncol < laser.triggerdist :
                    return True

        return False

    def _fire_laser(self) :
        if len(self._laser) > 0 :
            for las in self._laser :
                if las.hit :
                    for sho in self._shootingstar :
                        self._explosion.append(explosion(sho))
                    self._laser.clear()
                    self._shootingstar.clear()
                else :
                    for san in self._santa :
                        for sho in self._shootingstar :
                            las.update(san, sho)
        else :
            for san in self._santa :
                self._laser.append(laser(san))

        for las in self._laser :
            self._draw_object(las)
            

    def __str__(self) :
        # print("\033[" + str(self.nrow + 3) + "A")
        for row in range(self.nrow) :
            for col in range(self.ncol) :
                print(self._field[row][col], end='')
            print('')

        return ' '


def main() :
    # Don't rely on the system locale (may be latin-1 or ASCII): always emit UTF-8
    sys.stdout.reconfigure(encoding='utf-8')
    sf = snowfield()
    print(sf)

    while True :
        time.sleep(1)
        sf.let_it_snow()
        print(sf)


if __name__ == "__main__" :
    main()
