def main():
 import os,json
 print(json.dumps(dict(tool='WireGuard_Mesh_Failover_CLI',load=os.getloadavg())))
if __name__=="__main__": main()
