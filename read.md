📌 总览
XLeRobot 支持三种仿真后端，适用于不同场景：

仿真器	路径	适用场景
MuJoCo	mujoco	快速测试底盘+双臂运动，轻量级
ManiSkill	Maniskill	操作技能训练，强化学习，任务仿真
Isaac Sim	Isaac_sim	高保真物理仿真，与 Lightwheel AI 合作
1️⃣ MuJoCo 仿真（推荐入门）
最轻量、最容易上手，用键盘控制底盘和双臂。

安装与运行

```
cd simulation/mujoco
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python xlerobot_mujoco.py
```


功能介绍
底盘控制（全向轮）：

Home / End → 前后移动
Delete / Page Down → 左右横移
Insert / Page Up → 原地旋转
左臂控制（3个关节）：

Q / A → 肩部旋转
W / S → 肩部抬升
E / D → 肘部旋转
右臂控制（3个关节）：

U / J → 肩部旋转
I / K → 肩部抬升
O / L → 肘部旋转
有什么用途
✅ 快速验证机器人运动学模型
✅ 测试底盘+双臂的协调控制
✅ 无需真实硬件即可调试控制算法
✅ 60Hz 实时渲染，带 3D 可视化
2️⃣ ManiSkill 仿真（任务/强化学习）
专注于操作技能训练，支持多种任务和末端执行器控制。

安装与运行
参考 官方文档 安装 ManiSkill 后：

```
# 单臂版本键盘末端控制
python -m mani_skill.examples.demo_ctrl_action_ee_keyboard_single \
    -e "ReplicaCAD_SceneManipulation-v1" \
    -r "xlerobot_single" \
    --render-mode="human" \
    --shader="rt-fast" \
    -c "pd_joint_delta_pos"

# 或者直接运行本地脚本
cd simulation/Maniskill
python run_xlerobot_sim.py
```


已有示例脚本 (examples)
文件	功能
demo_ctrl_action.py	基础控制动作演示
demo_ctrl_action_ee_keyboard.py	键盘末端控制
demo_ctrl_action_ee_keyboard_single.py	单臂键盘末端控制
demo_ctrl_action_ee_xbox.py	Xbox 手柄控制
demo_ctrl_action_ee_VR.py	VR 手柄控制
demo_ctrl_ee_keyboard_record_dataset.py	键盘控制 + 数据集录制
demo_ctrl_action_ee_cam_rerun.py	相机回放
有什么用途
✅ 模仿学习：录制人类操作数据，训练机器人策略
✅ 强化学习：在 ReplicaCAD 场景中训练抓取/操作技能
✅ 多环境支持：PushCube、ReplicaCAD 等多种任务场景
✅ 数据集录制：直接生成训练数据集
3️⃣ Isaac Sim 仿真（高保真）
最高保真度，由英伟达 Isaac Sim 驱动。


```
# 推荐使用 Lightwheel AI 的 Leisaac 环境
# https://github.com/LightwheelAI/leisaac
```

有什么用途
✅ 照片级真实感渲染
✅ 精确的刚体/软体物理
✅ 适合 sim-to-real 迁移研究
✅ 大规模并行仿真
🎯 总结：该用哪个？
你的需求	推荐仿真器
快速体验，看看机器人长什么样	MuJoCo
调试底盘或关节控制算法	MuJoCo
训练机器人操作技能（RL/模仿学习）	ManiSkill
录制训练数据集	ManiSkill
高保真仿真/sim-to-real	Isaac Sim
最推荐的入门路径：先跑 MuJoCo（一行命令就能看到机器人动起来），再根据需要进入 ManiSkill 做任务训练。
