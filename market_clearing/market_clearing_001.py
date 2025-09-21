import pulp

# Create the problem (maximize social welfare)
prob = pulp.LpProblem("TwoBusMarketClearing", pulp.LpMaximize)

# Decision variables
p_W1 = pulp.LpVariable("Wind_W1", lowBound=0, upBound=20)
p_G1 = pulp.LpVariable("Gen_G1", lowBound=0, upBound=50)
p_G2 = pulp.LpVariable("Gen_G2", lowBound=0, upBound=100)
p_D1 = pulp.LpVariable("Demand_D1", lowBound=0, upBound=90)

# Objective: maximize welfare = value from demand - cost of generation
prob += 40 * p_D1 - (0 * p_W1 + 20 * p_G1 + 30 * p_G2), "SocialWelfare"

# Power balance: generation = demand
prob += p_W1 + p_G1 + p_G2 == p_D1, "PowerBalance"

# Transmission line capacity: flow from Bus 1 to Bus 2 ≤ 60 MW
# W1 and G1 are on Bus 1; D1 and G2 are on Bus 2
# So, net power flowing from Bus 1 to Bus 2 = (p_W1 + p_G1)
prob += p_W1 + p_G1 <= 60, "TransmissionLimit"

# Solve
prob.solve()

# Output
print("Status:", pulp.LpStatus[prob.status])
print("W1 Output (MW):", p_W1.varValue)
print("G1 Output (MW):", p_G1.varValue)
print("G2 Output (MW):", p_G2.varValue)
print("Demand Served (MW):", p_D1.varValue)
print("Total Social Welfare (€):", pulp.value(prob.objective))
