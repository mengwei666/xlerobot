#!/usr/bin/env python3
"""
XLeRobot ManiSkill 简易仿真运行脚本
- 跳过 sapien 3D 窗口
- 显示 PyGame 控制面板
- 按 Esc 退出
"""
import os
os.environ['DISPLAY'] = ':0'

import mani_skill.envs
import gymnasium as gym
import numpy as np
import pygame
import time
import sys

def main():
    print("启动 XLeRobot ManiSkill 仿真...")
    
    # 创建环境
    env = gym.make(
        'PushCube-v1',
        robot_uids='xlerobot',
        obs_mode='state',
        render_mode='rgb_array',
        num_envs=1,
    )
    obs, _ = env.reset(seed=2024)
    print("✅ 环境已创建")
    
    # 初始化 PyGame
    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("XLeRobot 控制面板")
    font = pygame.font.Font(None, 24)
    clock = pygame.time.Clock()
    
    action = np.zeros(env.action_space.shape, dtype=np.float32)
    running = True
    step = 0
    
    print("✅ 仿真运行中！点击 PyGame 窗口，按 WASD 控制底盘")
    
    while running:
        # 处理事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    obs, _ = env.reset()
                    action = np.zeros_like(action)
                    print("已重置")
        
        # 键盘控制
        keys = pygame.key.get_pressed()
        action[:] = 0
        
        # 底盘
        if keys[pygame.K_w]: action[0] = 0.5
        if keys[pygame.K_s]: action[0] = -0.5
        if keys[pygame.K_a]: action[1] = 0.3
        if keys[pygame.K_d]: action[1] = -0.3
        
        # 左臂末端
        if keys[pygame.K_8]: action[3] = 0.1
        if keys[pygame.K_u]: action[3] = -0.1
        if keys[pygame.K_9]: action[4] = 0.1
        if keys[pygame.K_i]: action[4] = -0.1
        
        # 右臂末端
        if keys[pygame.K_j]: action[8] = 0.1
        if keys[pygame.K_m]: action[8] = -0.1
        if keys[pygame.K_k]: action[9] = 0.1
        if keys[pygame.K_COMMA]: action[9] = -0.1
        
        # 仿真步进
        obs, reward, terminated, truncated, info = env.step(action)
        step += 1
        
        if (terminated | truncated).any():
            obs, _ = env.reset()
            print(f"场景重置 (步 {step})")
        
        # 绘制控制面板
        screen.fill((20, 20, 30))
        y = 20
        
        texts = [
            ("=== XLeRobot 控制面板 ===", (255, 200, 0)),
            ("", None),
            ("底盘: W前 S后 A左旋 D右旋", (180, 180, 255)),
            ("左臂末端: 8↑ U↓ 9前 I后", (180, 255, 180)),
            ("右臂末端: J↑ M↓ K前 ,后", (255, 180, 180)),
            ("夹爪: V左 B右    复位: R     退出: Esc", (255, 200, 100)),
            ("", None),
            (f"步数: {step}", (200, 200, 200)),
            (f"奖励: {reward.item():.3f}", (200, 200, 200)),
            (f"动作: {np.round(action, 3)}", (100, 255, 100)),
        ]
        
        for text, color in texts:
            if text:
                c = color if color else (255, 255, 255)
                surf = font.render(text, True, c)
                screen.blit(surf, (20, y))
            y += 30
        
        # 显示关节位置
        if hasattr(env.unwrapped, 'agent') and env.unwrapped.agent is not None:
            qpos = env.unwrapped.agent.robot.get_qpos()
            if hasattr(qpos, 'numpy'):
                qpos = qpos.cpu().numpy()
            qpos = qpos.squeeze()
            
            y += 10
            jt = font.render(f"关节位置: {np.round(qpos[:8], 2)}", True, (255, 200, 100))
            screen.blit(jt, (20, y))
            y += 25
            jt2 = font.render(f"          {np.round(qpos[8:], 2)}", True, (255, 200, 100))
            screen.blit(jt2, (20, y))
        
        pygame.display.flip()
        clock.tick(60)  # 60 FPS
    
    pygame.quit()
    env.close()
    print("仿真已退出")

if __name__ == "__main__":
    main()
