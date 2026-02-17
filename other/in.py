import gymnasium as gym #used for running env
from stable_baselines3 import PPO #used to train the model
from stable_baselines3.common.env_util import make_vec_env
#oppurtuna tells best learn speed to use as a parameter



env = gym.make("CartPole-v1", render_mode="human") #create the CartPole environment\
env.reset()
env.render()
model = PPO("MlpPolicy", env, verbose=1) #PPO model with MLP policy, Multi-Layer Perceptron, Proximal policy optimization = reinfrcement learning algorithm learning 
model.learn(total_timesteps=25000) #train the model for 25,000 timesteps
model.save("ppo_cartpole") #save the trained model

del model
model = PPO.load("ppo_cartpole") #load the trained model

obs = env.reset()
while True:
    action, obs = model.predict(obs) #predict the action using the trained model
    obs, rewards, terminated, truncated, info = env.step(action) #take the action in the environment
    env.render("human") #render the environment to visualize the action









#env= gym.make("CartPole-v1", render_mode="human") #PRIMER TO VISULAIZE

#env.reset()
#env.render() #environment rendering = env
#1frame so far
#for i in range(100): #100 steps
 ### env.render() 
    #if terminated or truncated:
     #   env.reset() 

#To run use cd "c:\Users\strep\Desktop\comp science\codenetwork ai babysteps\other" & python in.py then a new py window will open with it. 