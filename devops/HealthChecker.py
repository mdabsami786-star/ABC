import json 
import requests

def check_endpoint(name,url):
    try:
        response = requests.get(url,timeout=5)
        response.raise_for_status()
        data=response.json()

        if response.status_code==200 and data.get("status")=="healthy":
            return {"name":name,"url":url,"result":"healthy"}
        return {"name":name,"url":url,"result":"failed"}
    
    except requests.exceptions.Timeout:
        return {"name":name,"url":url,"result":"failed","reason":"timeout"}
    except requests.exceptions.ConnectionError:
        return {"name":name,"url":url,"result":"failed","reason":"connection error"}
    except requests.exceptions.HTTPError as e:
        return {"name":name,"url":url,"result":"failed","reason":f"HTTP error:{e}"}
    except ValueError:
        return {"name":name,"url":url,"result":"failed","reason":"response is not valid json"}
def main():
    try:
        with open("endpoints.json") as f:
            endpoints=json.load(f)["endpoints"]
    except FileNotFoundError:
        print(json.dumps({"error":"endpoints.json was not found"}))
        return
    
    results=[check_endpoint(e["name"],e["url"]) for e in endpoints]
    failures=[r for r in results if r["result"]=="failed"]

    summary={
        "total":len(results),
        "healthy":len(results) - len(failures),
        "failed":len(failures),
        "failures":failures
    }
    print(json.dumps(summary,indent=2))

if __name__=="__main__":
    main()