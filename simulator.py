import math

def estimate(vin=5, vf=1.2, rin=330, ctr=0.5, vcc=5, pullup=10000, vce_sat=0.2):
    if not all(map(math.isfinite,(vin,vf,rin,ctr,vcc,pullup,vce_sat))) or min(vin,vf,ctr,vce_sat)<0 or min(rin,pullup)<=0 or vcc<vce_sat:
        raise ValueError('Invalid parameters')
    led=max(0,(vin-vf)/rin)
    collector=min(led*ctr,(vcc-vce_sat)/pullup)
    return {'led_mA':led*1000,'collector_mA':collector*1000,'output_v':max(vce_sat,vcc-collector*pullup)}
if __name__ == '__main__': print(estimate())
