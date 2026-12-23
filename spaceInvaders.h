#pragma once
#include <M5StickCPlus2.h>

class Bullet;

class Player;

class Enemy;

void fire(auto bullets, Player player);

float d(int x1, int y1, int x2, int y2);

void invadeSpace();