#!/usr/bin/env python3
"""XLeRobot ManiSkill 3D 仿真 - 实时显示渲染场景"""
import os
os.environ['DISPLAY'] = ':0'

import mani_skill.envs
import gymnasium as gym
import numpy as np
import cv2

def main():
    print("启动 XLeRobot 3D 仿真场景...")
    
    env = gym.make(
        'PushCube-v1', robot_uids='xlerobot',
        obs_mode='sensor_data', render_mode='rgb_array', num_envs=1,
    )
    obs, _ = env.reset(seed=2024)
    print("✅ 已创建，按 ESC 退出")
    
    action = np.zeros(env.action_space.shape, dtype=np.float32)
    step = 0
    
    cv2.namedWindow('XLeRobot 3D 仿真场景', cv2.WINDOW_NORMAL)
    cv2.resizeWindow('XLeRobot 3D 仿真场景', 800, 600)
    
    while True:
        action[:] = 0
        key = cv2.waitKey(30) & 0xFF
        
        if key == 27: break
        if key == ord('r'):
            obs, _ = env.reset(); action[:] = 0; print("已重置")
        
        # 按键 -> 动作 (每次按键触发一次)
        k2a = {ord('w'):(0,0.5), ord('s'):(0,-0.5), ord('a'):(1,0.3), ord('d'):(1,-0.3),
               ord('8'):(3,0.05), ord('u'):(3,-0.05), ord('9'):(4,0.05), ord('i'):(4,-0.05),
               ord('j'):(8,0.05), ord('m'):(8,-0.05), ord('k'):(9,0.05), ord(','):(9,-0.05),
               ord('v'):(12,2.0), ord('b'):(13,2.0)}
        if key in k2a:
            idx, val = k2a[key]; action[idx] = val
        
        obs, reward, terminated, truncated, info = env.step(action)
        step += 1
        if (terminated | truncated).any():
            obs, _ = env.reset()
        
        # 渲染并显示
        img = env.render().cpu().numpy()[0]
        img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
        
        cv2.putText(img, f"Step: {step}", (10,30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
        cv2.putText(img, "W/S:前后 A/D:旋转 8/U:左臂 9/I:左臂 J/M:右臂 K/,:右臂 V/B:夹爪", 
                    (10,560), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200,200,200), 1)
        cv2.putText(img, "R:重置 ESC:退出", 
                    (10,580), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200,200,200), 1)
        
        cv2.imshow('XLeRobot 3D 仿真场景', img)
        
        if cv2.getWindowProperty('XLeRobot 3D 仿真场景', cv2.WND_PROP_VISIBLE) < 1:
            break
    
    cv2.destroyAllWindows()
    env.close()
    print("已退出")

if __name__ == "__main__":
    main()
