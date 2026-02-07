# Simulate realistic demand
merged['demand'] = merged['power_generated'].mean() * (0.6 + 0.4*np.sin((merged['hour']-6)/24*2*np.pi))

battery_capacity = 5000
battery_level = 0
actions = []

for solar, demand in zip(merged['power_generated'], merged['demand']):
    
    if solar > demand:
        battery_level = min(battery_capacity, battery_level + (solar-demand))
        actions.append("Charging Battery")
    else:
        deficit = demand - solar
        if battery_level > deficit:
            battery_level -= deficit
            actions.append("Discharging Battery")
        else:
            actions.append("Grid Backup")

merged['grid_action'] = actions
