"""用合成输入研究监测事件。对照组只统计输入，不运行策略，不输出车辆消息。"""
from openpilot.selfdrive.monitoring.test_monitoring import TestMonitoring, make_msg


if __name__ == '__main__':
  sleep = make_msg(True)
  sleep.leftDriverData.sleepProb = 0.9
  for name, frame, engaged in [('专注', make_msg(True), True), ('分心', make_msg(True, distracted=True), True),
                               ('未检测到人脸', make_msg(False), True), ('睡眠', sleep, False)]:
    frames = [frame] * 1200
    case = TestMonitoring()
    idle = [False] * len(frames)
    levels, state = case._run_seq(frames, idle, [engaged] * len(frames), idle)
    print(f'{name}（辅助驾驶={engaged}）：最高告警级别={max(levels)}，睡眠提示帧={case.sleep_alert_frames}，'
          f'结束时锁定={state.lockout_active}')
    print(f'  无监测对照：{sum(1 for _ in frames)} 帧，仅计数；告警与锁定状态不可观测。')
