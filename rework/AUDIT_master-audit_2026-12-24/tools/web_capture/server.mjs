import { pathToFileURL } from "node:url";
import path from "node:path";
const ROOT="G:/Programmierung/PlantLibrary/PlantLibrary_Dashboard";
const HERE="G:/Programmierung/PlantLibrary/.tmp/audit-2026-12-24/web-shots";
process.env.VITE_USE_MOCKS="false"; process.env.VITE_DEV_BYPASS_AUTH="false";
const {createServer}=await import(pathToFileURL(ROOT+"/node_modules/vite/dist/node/index.js"));
const react=(await import(pathToFileURL(ROOT+"/node_modules/@vitejs/plugin-react/dist/index.js"))).default;
const s=await createServer({configFile:false,root:ROOT,envDir:HERE+"/env",cacheDir:HERE+"/vite-cache",plugins:[react()],
 resolve:{alias:{"@":path.resolve(ROOT,"src")}},
 server:{port:5391,strictPort:true,host:"127.0.0.1",hmr:false,watch:null,fs:{allow:[ROOT,path.resolve(ROOT,"../PlantLibrary_SharedContracts/generated/typescript"),HERE+"/vite-cache"]}}});
await s.listen(); console.log("up pid",process.pid);
