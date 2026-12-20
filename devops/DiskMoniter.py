import subprocess
import logging

logging.basicConfig(
    filename="/var/log/python_monitor.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S"
)

class DiskMoniter:
    def get_usage(self):
        result=subprocess.run(["df","-h","/var/log"],capture_output=True,text=True)
        last_line=result.stdout.strip().splitlines()[-1]#to capture the last line
        use_column=last_line.split()[-2]#e.g 80%
        return int(use_column.rstrip("%"))#e.g 80

    def check_usage(self,threshold=85):
        percent=self.get_usage()
        logging.info("Disk usage is : ",percent," is above: ",threshold)

        if percent > threshold:
            logging.warning("Usage percent ",percent," is above the threshold: ",threshold)
            self.remediate()
        else:
            logging.info("Usage is OK")


    def remediate(self):
        cmd=["find","/var/log/app/","-type","f","-mtime","+7","-delete"]
        result=subprocess.run(cmd,capture_output=True,text=True)
        if result.returncode==0:
            logging.info("Old og files detected")
        else:
            logging.error("Cleanup failed ",result.stderr)

if __name__=="__main__":
    DiskMoniter().check_usage(threshold=85)