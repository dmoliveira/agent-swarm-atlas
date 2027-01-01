import {createInterface} from 'node:readline'
import {performance} from 'node:perf_hooks'
import {SendMessageRequest, Message} from '@a2a-js/sdk'
import {ClientFactory} from '@a2a-js/sdk/client'

const base=process.argv[2]
if(!/^http:\/\/127\.0\.0\.1:\d+$/.test(base)) throw Error('Loopback only')
const original=globalThis.fetch
let unavailable=false
globalThis.fetch=async(resource,options)=>{
  if(new URL(resource.url??resource).origin!==base) throw Error('Unexpected host')
  const response=await original(resource,{...options,redirect:'error'})
  unavailable=response.status===503
  return response
}
const client=await new ClientFactory().createFromUrl(base)
for await(const line of createInterface({input:process.stdin})){
  const {policy,id}=JSON.parse(line)
  const send=async attempt=>{
    unavailable=false
    const keyed=['memory','sqlite','first','last'].includes(policy)||(policy==='late'&&attempt===2)
    const text=JSON.stringify({ticket:id,key:keyed?id:null})
    const request=SendMessageRequest.fromJSON({message:{
      messageId:id+'-'+attempt,role:'ROLE_USER',parts:[{text}]
    }})
    try{
      const result=await client.sendMessage(request)
      return Message.toJSON(result).parts[0].text
    }catch(e){
      if(!unavailable) throw e
      return ''
    }
  }
  const lookup=async()=>{
      const record=await fetch(base+'/record/'+id)
      if(!record.ok)throw Error('Lookup failed')
      return (await record.json()).receipt
  }
  const start=performance.now()
  let reply=await send(1)
  if(!reply&&policy!=='stop'){
    if(policy==='lookup'||policy==='first'){
      reply=await lookup()
    }
    if(!reply)reply=await send(2)
    if(!reply&&policy==='last')reply=await lookup()
  }
  process.stdout.write(JSON.stringify({reply,ms:+(performance.now()-start).toFixed(3)})+'\n')
}
