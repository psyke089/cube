set -eu
oc=$(echo /nix/store/*-opencascade-occt-*/include/opencascade)
g++ -std=c++17 -w -O2 -I"$oc" -L"$oc/../../lib" build/step.cpp -o build/step -lTKSTEP -lTKXSBase -lTKBO -lTKBool -lTKShHealing -lTKTopAlgo -lTKBRep -lTKG3d -lTKGeomBase -lTKMath -lTKernel
build/step
