FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");

Modules::import(path : "cae96d2e2621d0de3d189d10", version : "c93ba3b4fbd66b3f386ece4c");
// Radial carrier replacement, after T-frame, cable guides and wiring.
// All nominal centers are in the level, zero-lift workspace frame in mm.
const priorSupports = [
    [0, 0, vector(-328.0947,69.5787,-349.5), vector(143.6107,99.1574,43.0)],
    [0, 0, vector(-308.0638,75.7131,-361.0), vector(88.5387,67.594,8.0)],
    [0, 0, vector(-338.6647,54.0375,-364.0), vector(5.5,5.5,11.0)],
    [0, 0, vector(-338.6647,54.0375,-367.0), vector(4.38,4.38,4.0)],
    [0, 0, vector(-318.2641,68.4879,-364.0), vector(5.5,5.5,11.0)],
    [0, 0, vector(-318.2641,68.4879,-367.0), vector(4.38,4.38,4.0)],
    [0, 0, vector(-297.8635,82.9384,-364.0), vector(5.5,5.5,11.0)],
    [0, 0, vector(-297.8635,82.9384,-367.0), vector(4.38,4.38,4.0)],
    [0, 0, vector(-277.4629,97.3888,-364.0), vector(5.5,5.5,11.0)],
    [0, 0, vector(-277.4629,97.3888,-367.0), vector(4.38,4.38,4.0)],
    [0, 1, vector(-314.9997,70.8002,-357.0), vector(42.8753,41.1854,10.0)],
    [0, 1, vector(-315.0,70.8,-346.0), vector(42.1782,43.7491,12.0)],
    [0, 1, vector(-315.0,70.8,-336.7), vector(33.6242,34.3858,6.6)],
    [0, 1, vector(-315.34,58.3046,-343.5), vector(5.5,5.5,23.0)],
    [0, 1, vector(-326.9004,74.6251,-343.5), vector(5.5,5.5,23.0)],
    [0, 1, vector(-303.0996,66.9749,-343.5), vector(5.5,5.5,23.0)],
    [0, 1, vector(-314.66,83.2954,-343.5), vector(5.5,5.5,23.0)],
    [0, 2, vector(-315.0,70.8,-340.5), vector(16.0,16.0,15.0)],
    [0, 2, vector(-315.0,70.8,-324.5), vector(4.94,4.94,30.0)],
    [0, 2, vector(-315.0,70.8,-329.0), vector(7.0,7.0,8.0)],
    [0, 2, vector(-315.0,70.8,-320.0), vector(8.3932,9.1979,10.0)],
    [1, 0, vector(-61.9053,69.5787,-349.5), vector(143.6107,99.1574,43.0)],
    [1, 0, vector(-81.9362,75.7131,-361.0), vector(88.5387,67.594,8.0)],
    [1, 0, vector(-51.3353,54.0375,-364.0), vector(5.5,5.5,11.0)],
    [1, 0, vector(-51.3353,54.0375,-367.0), vector(4.38,4.38,4.0)],
    [1, 0, vector(-71.7359,68.4879,-364.0), vector(5.5,5.5,11.0)],
    [1, 0, vector(-71.7359,68.4879,-367.0), vector(4.38,4.38,4.0)],
    [1, 0, vector(-92.1365,82.9384,-364.0), vector(5.5,5.5,11.0)],
    [1, 0, vector(-92.1365,82.9384,-367.0), vector(4.38,4.38,4.0)],
    [1, 0, vector(-112.5371,97.3888,-364.0), vector(5.5,5.5,11.0)],
    [1, 0, vector(-112.5371,97.3888,-367.0), vector(4.38,4.38,4.0)],
    [1, 1, vector(-75.0003,70.8002,-357.0), vector(42.8753,41.1854,10.0)],
    [1, 1, vector(-75.0,70.8,-346.0), vector(42.1782,43.7491,12.0)],
    [1, 1, vector(-75.0,70.8,-336.7), vector(33.6242,34.3858,6.6)],
    [1, 1, vector(-63.0996,74.6251,-343.5), vector(5.5,5.5,23.0)],
    [1, 1, vector(-74.66,58.3046,-343.5), vector(5.5,5.5,23.0)],
    [1, 1, vector(-75.34,83.2954,-343.5), vector(5.5,5.5,23.0)],
    [1, 1, vector(-86.9004,66.9749,-343.5), vector(5.5,5.5,23.0)],
    [1, 2, vector(-75.0,70.8,-340.5), vector(16.0,16.0,15.0)],
    [1, 2, vector(-75.0,70.8,-324.5), vector(4.94,4.94,30.0)],
    [1, 2, vector(-75.0,70.8,-329.0), vector(7.0,7.0,8.0)],
    [1, 2, vector(-75.0,70.8,-320.0), vector(8.3932,9.1979,10.0)],
    [2, 0, vector(-202.3256,307.325,-348.7), vector(55.5488,185.05,44.6)],
    [2, 0, vector(-195.0,267.3,-361.0), vector(12.0,100.0,8.0)],
    [2, 0, vector(-195.0,304.8,-364.0), vector(5.5,5.5,11.0)],
    [2, 0, vector(-195.0,304.8,-367.0), vector(4.38,4.38,4.0)],
    [2, 0, vector(-195.0,279.8,-364.0), vector(5.5,5.5,11.0)],
    [2, 0, vector(-195.0,279.8,-367.0), vector(4.38,4.38,4.0)],
    [2, 0, vector(-195.0,254.8,-364.0), vector(5.5,5.5,11.0)],
    [2, 0, vector(-195.0,254.8,-367.0), vector(4.38,4.38,4.0)],
    [2, 0, vector(-195.0,229.8,-364.0), vector(5.5,5.5,11.0)],
    [2, 0, vector(-195.0,229.8,-367.0), vector(4.38,4.38,4.0)],
    [2, 1, vector(-195.0,275.7996,-357.0), vector(27.0,35.6884,10.0)],
    [2, 1, vector(-195.0,275.8,-346.0), vector(34.6,28.0,12.0)],
    [2, 1, vector(-195.0,275.8,-336.7), vector(28.0,24.8,6.6)],
    [2, 1, vector(-205.0,283.3,-343.5), vector(5.5,5.5,23.0)],
    [2, 1, vector(-185.0,283.3,-343.5), vector(5.5,5.5,23.0)],
    [2, 1, vector(-205.0,268.3,-343.5), vector(5.5,5.5,23.0)],
    [2, 1, vector(-185.0,268.3,-343.5), vector(5.5,5.5,23.0)],
    [2, 2, vector(-195.0,275.8,-340.5), vector(16.0,16.0,15.0)],
    [2, 2, vector(-195.0,275.8,-324.5), vector(4.94,4.94,30.0)],
    [2, 2, vector(-195.0,275.8,-329.0), vector(7.0,7.0,8.0)],
    [2, 2, vector(-195.0,275.8,-320.0), vector(8.0,9.2376,10.0)],
    [1, 0, vector(-23.8685,36.0,-369.0), vector(4.4,4.4,4.0)],
    [0, 0, vector(-349.8685,36.0,-369.0), vector(4.4,4.4,4.0)],
    [2, 0, vector(-203.1315,358.0,-369.0), vector(4.4,4.4,4.0)],
    [1, 0, vector(-32.0,27.8685,-369.0), vector(4.4,4.4,4.0)],
    [1, 0, vector(-40.1315,36.0,-369.0), vector(4.4,4.4,4.0)],
    [1, 0, vector(-32.0,44.1315,-369.0), vector(4.4,4.4,4.0)],
    [0, 0, vector(-358.0,27.8685,-369.0), vector(4.4,4.4,4.0)],
    [0, 0, vector(-366.1315,36.0,-369.0), vector(4.4,4.4,4.0)],
    [2, 0, vector(-195.0,366.1315,-369.0), vector(4.4,4.4,4.0)],
    [2, 0, vector(-186.8685,358.0,-369.0), vector(4.4,4.4,4.0)],
    [0, 0, vector(-358.0,44.1315,-369.0), vector(4.4,4.4,4.0)],
    [2, 0, vector(-195.0,349.8685,-369.0), vector(4.4,4.4,4.0)],
    [0, 2, vector(-317.3,70.8,-311.45), vector(13.0,7.7,4.3)],
    [1, 2, vector(-77.3,70.8,-311.45), vector(13.0,7.7,4.3)],
    [2, 2, vector(-195.0,273.5,-311.45), vector(7.7,13.0,4.3)]
];
const v3Modules = [
    [0, 0, vector(-327.7229,70.0873,-351.25), vector(144.3542,100.1746,46.5), "V3 FL - Machined arm", vector(0.2863,0.3686,0.4431)],
    [0, 0, vector(-308.06379,75.71315,-364.0), vector(88.53866,67.59403,8.0), "V3 FL - MGN12 100 rail", vector(0.6431,0.698,0.7569)],
    [0, 0, vector(-338.66471,54.0375,-367.0), vector(5.5,5.5,11.0), "V3 FL - Rail M3x8 1", vector(0.2078,0.2667,0.3412)],
    [0, 0, vector(-318.2641,68.48793,-367.0), vector(5.5,5.5,11.0), "V3 FL - Rail M3x8 2", vector(0.2078,0.2667,0.3412)],
    [0, 0, vector(-297.86349,82.93836,-367.0), vector(5.5,5.5,11.0), "V3 FL - Rail M3x8 3", vector(0.2078,0.2667,0.3412)],
    [0, 0, vector(-277.46287,97.3888,-367.0), vector(5.5,5.5,11.0), "V3 FL - Rail M3x8 4", vector(0.2078,0.2667,0.3412)],
    [0, 1, vector(-314.99967,70.80023,-360.0), vector(42.87529,41.18544,10.0), "V3 FL - MGN12C short", vector(0.2078,0.2667,0.3412)],
    [0, 1, vector(-315.0,70.8,-343.8), vector(42.94282,44.94208,22.4), "V3 FL - Bearing saddle", vector(0.0706,0.4745,0.5647)],
    [0, 1, vector(-315.34001,58.30463,-353.3), vector(5.5,5.5,9.0), "V3 FL - Foot M3x6 1", vector(0.6431,0.698,0.7569)],
    [0, 1, vector(-326.90036,74.62511,-353.3), vector(5.5,5.5,9.0), "V3 FL - Foot M3x6 2", vector(0.6431,0.698,0.7569)],
    [0, 1, vector(-303.09964,66.97489,-353.3), vector(5.5,5.5,9.0), "V3 FL - Foot M3x6 3", vector(0.6431,0.698,0.7569)],
    [0, 1, vector(-314.65999,83.29537,-353.3), vector(5.5,5.5,9.0), "V3 FL - Foot M3x6 4", vector(0.6431,0.698,0.7569)],
    [0, 3, vector(-315.0,70.8,-340.0), vector(27.48846,29.65432,7.8), "V3 FL - Swing bracket", vector(0.8627,0.5137,0.1961)],
    [0, 3, vector(-316.81506,69.10097,-340.0), vector(20.14271,16.20965,7.0), "V3 FL - Eye pin D4 L12 M3", vector(0.2078,0.2667,0.3412)],
    [0, 3, vector(-315.0,70.8,-340.0), vector(9.44163,9.52,9.52), "V3 FL - SA4 inner ball", vector(0.7804,0.8118,0.8392)],
    [0, 1, vector(-305.75172,57.74361,-340.0), vector(11.19377,9.52772,11.0), "V3 FL - 694ZZ 4x11x4 B", vector(0.7804,0.8118,0.8392)],
    [0, 3, vector(-307.16787,59.74287,-340.0), vector(5.18516,3.87612,6.0), "V3 FL - Ring shim 0.5 B", vector(0.6431,0.698,0.7569)],
    [0, 3, vector(-306.96556,59.45726,-340.0), vector(5.01175,3.63131,6.0), "V3 FL - Ring shim 0.2 B", vector(0.8627,0.5137,0.1961)],
    [0, 3, vector(-304.45118,55.90755,-340.0), vector(5.18516,3.87612,6.0), "V3 FL - Head shim 0.5 B", vector(0.6431,0.698,0.7569)],
    [0, 3, vector(-305.35323,57.7646,-340.0), vector(11.58551,13.61452,7.0), "V3 FL - Pivot D4 L4 M3 B", vector(0.2078,0.2667,0.3412)],
    [0, 1, vector(-324.24828,83.85639,-340.0), vector(11.19377,9.52772,11.0), "V3 FL - 694ZZ 4x11x4 A", vector(0.7804,0.8118,0.8392)],
    [0, 3, vector(-322.83213,81.85713,-340.0), vector(5.18516,3.87612,6.0), "V3 FL - Ring shim 0.5 A", vector(0.6431,0.698,0.7569)],
    [0, 3, vector(-323.03444,82.14274,-340.0), vector(5.01175,3.63131,6.0), "V3 FL - Ring shim 0.2 A", vector(0.8627,0.5137,0.1961)],
    [0, 3, vector(-325.54882,85.69245,-340.0), vector(5.18516,3.87612,6.0), "V3 FL - Head shim 0.5 A", vector(0.6431,0.698,0.7569)],
    [0, 3, vector(-324.64677,83.8354,-340.0), vector(11.58551,13.61452,7.0), "V3 FL - Pivot D4 L4 M3 A", vector(0.2078,0.2667,0.3412)],
    [0, 2, vector(-315.0,70.8,-328.5), vector(12.02313,14.09379,37.0), "V3 FL - SA4T-K M4 RH", vector(0.6431,0.698,0.7569)],
    [0, 2, vector(-315.0,70.8,-317.0), vector(10.0,10.0,4.0), "V3 FL - M4 flanged jam nut", vector(0.2078,0.2667,0.3412)],
    [0, 2, vector(-315.0,70.8,-311.62), vector(5.8,9.9,3.86), "V3 FL - 2020 M4 slot nut", vector(0.6431,0.698,0.7569)],
    [1, 0, vector(-62.2771,70.0873,-351.25), vector(144.3542,100.1746,46.5), "V3 FR - Machined arm", vector(0.2863,0.3686,0.4431)],
    [1, 0, vector(-81.93621,75.71315,-364.0), vector(88.53866,67.59403,8.0), "V3 FR - MGN12 100 rail", vector(0.6431,0.698,0.7569)],
    [1, 0, vector(-51.33529,54.0375,-367.0), vector(5.5,5.5,11.0), "V3 FR - Rail M3x8 1", vector(0.2078,0.2667,0.3412)],
    [1, 0, vector(-71.7359,68.48793,-367.0), vector(5.5,5.5,11.0), "V3 FR - Rail M3x8 2", vector(0.2078,0.2667,0.3412)],
    [1, 0, vector(-92.13651,82.93836,-367.0), vector(5.5,5.5,11.0), "V3 FR - Rail M3x8 3", vector(0.2078,0.2667,0.3412)],
    [1, 0, vector(-112.53713,97.3888,-367.0), vector(5.5,5.5,11.0), "V3 FR - Rail M3x8 4", vector(0.2078,0.2667,0.3412)],
    [1, 1, vector(-75.00033,70.80023,-360.0), vector(42.87529,41.18544,10.0), "V3 FR - MGN12C short", vector(0.2078,0.2667,0.3412)],
    [1, 1, vector(-75.0,70.8,-343.8), vector(42.94282,44.94208,22.4), "V3 FR - Bearing saddle", vector(0.0706,0.4745,0.5647)],
    [1, 1, vector(-63.09964,74.62511,-353.3), vector(5.5,5.5,9.0), "V3 FR - Foot M3x6 1", vector(0.6431,0.698,0.7569)],
    [1, 1, vector(-74.65999,58.30463,-353.3), vector(5.5,5.5,9.0), "V3 FR - Foot M3x6 2", vector(0.6431,0.698,0.7569)],
    [1, 1, vector(-75.34001,83.29537,-353.3), vector(5.5,5.5,9.0), "V3 FR - Foot M3x6 3", vector(0.6431,0.698,0.7569)],
    [1, 1, vector(-86.90036,66.97489,-353.3), vector(5.5,5.5,9.0), "V3 FR - Foot M3x6 4", vector(0.6431,0.698,0.7569)],
    [1, 3, vector(-75.0,70.8,-340.0), vector(27.48846,29.65432,7.8), "V3 FR - Swing bracket", vector(0.8627,0.5137,0.1961)],
    [1, 3, vector(-73.18494,69.10097,-340.0), vector(20.14271,16.20965,7.0), "V3 FR - Eye pin D4 L12 M3", vector(0.2078,0.2667,0.3412)],
    [1, 3, vector(-75.0,70.8,-340.0), vector(9.44163,9.52,9.52), "V3 FR - SA4 inner ball", vector(0.7804,0.8118,0.8392)],
    [1, 1, vector(-65.75172,83.85639,-340.0), vector(11.19377,9.52772,11.0), "V3 FR - 694ZZ 4x11x4 B", vector(0.7804,0.8118,0.8392)],
    [1, 3, vector(-67.16787,81.85713,-340.0), vector(5.18516,3.87612,6.0), "V3 FR - Ring shim 0.5 B", vector(0.6431,0.698,0.7569)],
    [1, 3, vector(-66.96556,82.14274,-340.0), vector(5.01175,3.63131,6.0), "V3 FR - Ring shim 0.2 B", vector(0.8627,0.5137,0.1961)],
    [1, 3, vector(-64.45118,85.69245,-340.0), vector(5.18516,3.87612,6.0), "V3 FR - Head shim 0.5 B", vector(0.6431,0.698,0.7569)],
    [1, 3, vector(-65.35323,83.8354,-340.0), vector(11.58551,13.61452,7.0), "V3 FR - Pivot D4 L4 M3 B", vector(0.2078,0.2667,0.3412)],
    [1, 1, vector(-84.24828,57.74361,-340.0), vector(11.19377,9.52772,11.0), "V3 FR - 694ZZ 4x11x4 A", vector(0.7804,0.8118,0.8392)],
    [1, 3, vector(-82.83213,59.74287,-340.0), vector(5.18516,3.87612,6.0), "V3 FR - Ring shim 0.5 A", vector(0.6431,0.698,0.7569)],
    [1, 3, vector(-83.03444,59.45726,-340.0), vector(5.01175,3.63131,6.0), "V3 FR - Ring shim 0.2 A", vector(0.8627,0.5137,0.1961)],
    [1, 3, vector(-85.54882,55.90755,-340.0), vector(5.18516,3.87612,6.0), "V3 FR - Head shim 0.5 A", vector(0.6431,0.698,0.7569)],
    [1, 3, vector(-84.64677,57.7646,-340.0), vector(11.58551,13.61452,7.0), "V3 FR - Pivot D4 L4 M3 A", vector(0.2078,0.2667,0.3412)],
    [1, 2, vector(-75.0,70.8,-328.5), vector(12.02313,14.09379,37.0), "V3 FR - SA4T-K M4 RH", vector(0.6431,0.698,0.7569)],
    [1, 2, vector(-75.0,70.8,-317.0), vector(10.0,10.0,4.0), "V3 FR - M4 flanged jam nut", vector(0.2078,0.2667,0.3412)],
    [1, 2, vector(-75.0,70.8,-311.62), vector(5.8,9.9,3.86), "V3 FR - 2020 M4 slot nut", vector(0.6431,0.698,0.7569)],
    [2, 0, vector(-202.32559,307.325,-350.45), vector(55.54882,185.05,48.1), "V3 Rear - Machined arm", vector(0.2863,0.3686,0.4431)],
    [2, 0, vector(-195.0,267.3,-364.0), vector(12.0,100.0,8.0), "V3 Rear - MGN12 100 rail", vector(0.6431,0.698,0.7569)],
    [2, 0, vector(-195.0,304.8,-367.0), vector(5.5,5.5,11.0), "V3 Rear - Rail M3x8 1", vector(0.2078,0.2667,0.3412)],
    [2, 0, vector(-195.0,279.8,-367.0), vector(5.5,5.5,11.0), "V3 Rear - Rail M3x8 2", vector(0.2078,0.2667,0.3412)],
    [2, 0, vector(-195.0,254.8,-367.0), vector(5.5,5.5,11.0), "V3 Rear - Rail M3x8 3", vector(0.2078,0.2667,0.3412)],
    [2, 0, vector(-195.0,229.8,-367.0), vector(5.5,5.5,11.0), "V3 Rear - Rail M3x8 4", vector(0.2078,0.2667,0.3412)],
    [2, 1, vector(-195.0,275.7996,-360.0), vector(27.0,35.68837,10.0), "V3 Rear - MGN12C short", vector(0.2078,0.2667,0.3412)],
    [2, 1, vector(-195.0,275.8,-343.8), vector(36.4,28.0,22.4), "V3 Rear - Bearing saddle", vector(0.0706,0.4745,0.5647)],
    [2, 1, vector(-205.0,283.3,-353.3), vector(5.5,5.5,9.0), "V3 Rear - Foot M3x6 1", vector(0.6431,0.698,0.7569)],
    [2, 1, vector(-185.0,283.3,-353.3), vector(5.5,5.5,9.0), "V3 Rear - Foot M3x6 2", vector(0.6431,0.698,0.7569)],
    [2, 1, vector(-205.0,268.3,-353.3), vector(5.5,5.5,9.0), "V3 Rear - Foot M3x6 3", vector(0.6431,0.698,0.7569)],
    [2, 1, vector(-185.0,268.3,-353.3), vector(5.5,5.5,9.0), "V3 Rear - Foot M3x6 4", vector(0.6431,0.698,0.7569)],
    [2, 3, vector(-195.0,275.8,-340.0), vector(26.6,17.5,7.8), "V3 Rear - Swing bracket", vector(0.8627,0.5137,0.1961)],
    [2, 3, vector(-195.0,277.3,-340.0), vector(7.0,21.5,7.0), "V3 Rear - Eye pin D4 L12 M3", vector(0.2078,0.2667,0.3412)],
    [2, 3, vector(-195.0,275.8,-340.0), vector(9.52,7.0,9.52), "V3 Rear - SA4 inner ball", vector(0.7804,0.8118,0.8392)],
    [2, 1, vector(-211.0,275.8,-340.0), vector(4.0,11.0,11.0), "V3 Rear - 694ZZ 4x11x4 B", vector(0.7804,0.8118,0.8392)],
    [2, 3, vector(-208.55,275.8,-340.0), vector(0.5,6.0,6.0), "V3 Rear - Ring shim 0.5 B", vector(0.6431,0.698,0.7569)],
    [2, 3, vector(-208.9,275.8,-340.0), vector(0.2,6.0,6.0), "V3 Rear - Ring shim 0.2 B", vector(0.8627,0.5137,0.1961)],
    [2, 3, vector(-213.25,275.8,-340.0), vector(0.5,6.0,6.0), "V3 Rear - Head shim 0.5 B", vector(0.6431,0.698,0.7569)],
    [2, 3, vector(-210.25,275.8,-340.0), vector(13.5,7.0,7.0), "V3 Rear - Pivot D4 L4 M3 B", vector(0.2078,0.2667,0.3412)],
    [2, 1, vector(-179.0,275.8,-340.0), vector(4.0,11.0,11.0), "V3 Rear - 694ZZ 4x11x4 A", vector(0.7804,0.8118,0.8392)],
    [2, 3, vector(-181.45,275.8,-340.0), vector(0.5,6.0,6.0), "V3 Rear - Ring shim 0.5 A", vector(0.6431,0.698,0.7569)],
    [2, 3, vector(-181.1,275.8,-340.0), vector(0.2,6.0,6.0), "V3 Rear - Ring shim 0.2 A", vector(0.8627,0.5137,0.1961)],
    [2, 3, vector(-176.75,275.8,-340.0), vector(0.5,6.0,6.0), "V3 Rear - Head shim 0.5 A", vector(0.6431,0.698,0.7569)],
    [2, 3, vector(-179.75,275.8,-340.0), vector(13.5,7.0,7.0), "V3 Rear - Pivot D4 L4 M3 A", vector(0.2078,0.2667,0.3412)],
    [2, 2, vector(-195.0,275.8,-328.5), vector(14.0,5.3,37.0), "V3 Rear - SA4T-K M4 RH", vector(0.6431,0.698,0.7569)],
    [2, 2, vector(-195.0,275.8,-317.0), vector(10.0,10.0,4.0), "V3 Rear - M4 flanged jam nut", vector(0.2078,0.2667,0.3412)],
    [2, 2, vector(-195.0,275.8,-311.62), vector(9.9,5.8,3.86), "V3 Rear - 2020 M4 slot nut", vector(0.6431,0.698,0.7569)]
];

annotation { "Feature Type Name" : "Hybrid V3 - SA4 tilt" }
export const fitHybridV3 = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Highlight bearing mounts", "Default" : true }
        definition.highlight is boolean;
    }
    {
        const place = getVariable(context, "bedWirePose");
        const anchors = [vector(-315,70.8,-340), vector(-75,70.8,-340), vector(-195,275.8,-340)];
        var shift = [];
        var lift = [];
        var slide = [];
        for (var k = 0; k < 3; k += 1)
        {
            const p = anchors[k];
            const offset = (place * (p * millimeter)) / millimeter - p;
            const xy = vector(offset[0],offset[1],0);
            const direction = normalize(vector(-195,155.8,-340) - p);
            const value = dot(xy,direction);
            if (norm(xy - direction * value) > 0.05)
                throw regenError("Check radial alignment at station " ~ (k+1));
            if (value < -14.5 || value > 31.5)
                throw regenError("The V3 slide is outside the physical stops.");
            shift = append(shift,offset);
            lift = append(lift,vector(0,0,offset[2]));
            slide = append(slide,value);
        }
        const frame = coordSystem(place * (vector(0,0,0) * millimeter), place.linear * vector(1,0,0), place.linear * vector(0,0,1));
        var remove = [];
        var matchedOld = {};
        for (var item in evaluateQuery(context, qBodyType(qEverything(EntityType.BODY),BodyType.SOLID)))
        {
            const bb = evBox3d(context, {"topology":item, "tight":true});
            const pt = (bb.minCorner + bb.maxCorner)/(2*millimeter);
            const ext = (bb.maxCorner - bb.minCorner)/millimeter;
            if (pt[2] > -165 || pt[2] < -495) continue;
            var at = -1;
            for (var j = 0; j < size(priorSupports); j += 1)
            {
                const ref = priorSupports[j];
                if (ref[1]==2) continue;
                if (norm(pt - ref[2] - (ref[1]==1 ? shift[ref[0]] : lift[ref[0]])) < 0.18 && norm(ext - ref[3]) < 0.25)
                {
                    at = j;
                    break;
                }
            }
            if (at < 0)
            {
                const localPt = (inverse(place) * (pt * millimeter)) / millimeter;
                for (var j = 0; j < size(priorSupports); j += 1)
                {
                    const ref = priorSupports[j];
                    if (ref[1]!=2 || norm(localPt - ref[2]) > 6) continue;
                    const boxB = evBox3d(context, {"topology":item,"tight":true,"cSys":frame});
                    if (norm((boxB.minCorner+boxB.maxCorner)/(2*millimeter)-ref[2]) < 0.18 &&
                        norm((boxB.maxCorner-boxB.minCorner)/millimeter-ref[3]) < 0.25)
                    {
                        at = j;
                        break;
                    }
                }
            }
            if (at < 0) continue;
            if (matchedOld[at] == true) throw regenError("Duplicate V2 lift component " ~ at);
            matchedOld[at] = true;
            remove = append(remove,item);
        }
        if (size(remove) != 78)
        {
            var missing = "";
            for (var i=0;i<78;i+=1) if (matchedOld[i] != true) missing ~= " " ~ i;
            throw regenError("Check original lift. Missing references" ~ missing);
        }
        opDeleteBodies(context,id+"parkV2",{"entities":qUnion(remove)});
        var inst = newInstantiator(id+"newSupports");
        const source = addInstance(inst, Modules::build, {});
        instantiate(context,inst);
        const parts = evaluateQuery(context,qBodyType(source,BodyType.SOLID));
        if (size(parts)!=84) throw regenError("Expected 84 V3 bodies. Received " ~ size(parts));
        var groups = [[],[],[],[],[],[],[],[],[],[]];
        var used = {};
        const swap = getVariable(context,"swapColors");
        const main = getVariable(context, (swap==1 ? "accentRGB" : "mainRGB"));
        const accent = getVariable(context, (swap==1 ? "mainRGB" : "accentRGB"));
        for (var part in parts)
        {
            const bb = evBox3d(context,{"topology":part,"tight":true});
            const pt = (bb.minCorner+bb.maxCorner)/(2*millimeter);
            const ext = (bb.maxCorner-bb.minCorner)/millimeter;
            var at = -1;
            for (var j=0;j<size(v3Modules);j+=1)
            {
                if (norm(pt-v3Modules[j][2]) < 0.20 && norm(ext-v3Modules[j][3]) < 0.28)
                {
                    at = j;
                    break;
                }
            }
            if (at<0) throw regenError("No match at " ~ pt ~ " size " ~ ext);
            if (used[at]==true) throw regenError("Duplicate V3 body " ~ at);
            used[at]=true;
            const ref = v3Modules[at];
            const key = (ref[1]==2 ? 6 : ref[0] + (ref[1]==3 ? 7 : 3 * ref[1]));
            groups[key] = append(groups[key],part);
            setProperty(context,{"entities":part,"propertyType":PropertyType.NAME,"value":ref[4]});
            var rgb=ref[5];
            if (!definition.highlight && at % 28 == 0) rgb=vector(main[0],main[1],main[2])/255;
            if (!definition.highlight && (at % 28 == 7 || at % 28 == 12)) rgb=vector(accent[0],accent[1],accent[2])/255;
            setProperty(context,{"entities":part,"propertyType":PropertyType.APPEARANCE,"value":color(rgb[0],rgb[1],rgb[2])});
        }
        for (var i=0;i<6;i+=1)
        {
            const delta=i<3 ? lift[i] : shift[i-3];
            if (norm(delta)>0.000001)
                opTransform(context,id+("station"~i),{"bodies":qUnion(groups[i]),"transform":transform(delta*millimeter)});
        }
        if (norm(shift[0])+norm(shift[1])+norm(shift[2])>0.000001)
            opTransform(context,id+"studs",{"bodies":qUnion(groups[6]),"transform":place});
        const normal = place.linear * vector(0,0,1);
        if (normal[2] < 0.866024) throw regenError("Outside the 30 degree design study.");
        var angles = [];
        var misalign = [];
        for (var i=0;i<3;i+=1)
        {
            const u = normalize(vector(-195,155.8,-340)-anchors[i]);
            const v = cross(vector(0,0,1), u);
            const a = atan2(dot(normal,u),normal[2]);
            const rot = rotationAround(line(anchors[i]*millimeter,v),a);
            angles = append(angles,a);
            misalign = append(misalign,angleBetween(rot.linear*u, place.linear*u));
            if (norm(shift[i])>0.000001 || abs(a)>0.000001*degree)
                opTransform(context,id+("swing"~i),{"bodies":qUnion(groups[7+i]),"transform":transform(shift[i]*millimeter)*rot});
        }
        setVariable(context,"v3RockerAngles",angles);
        setVariable(context,"v3ResidualAngles",misalign);
        setVariable(context,"v3SlideMM",slide);
    });
