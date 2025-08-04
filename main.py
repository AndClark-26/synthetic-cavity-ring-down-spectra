import yaml
import numpy as np
import matplotlib.pyplot as plt

with open('config.yaml') as config:
    parameters = yaml.safe_load(config)

t = np.linspace(0, 0.00001, 100)
n = parameters["refraction_index"]
alpha = parameters["absorption_coefficient"]
l = parameters["length"]
c = parameters["c"]
R = parameters["reflectivity"]

Tau0 = (n/c) * l/(1-R)
Tau = (n/c) * l/(1-R + alpha*l)
I0 = np.exp(-t/Tau0)
I = np.exp(-t/Tau)

plt.plot(t*10**6, I0)
plt.plot(t*10**6, I)
plt.legend(['I0', 'I'])
plt.xlabel(r'Time ($\mu$s)')
plt.ylabel('Intensity (au)')
plt.title('Synthetic CRD Spectra')
plt.show()