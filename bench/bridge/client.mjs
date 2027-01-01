import {createInterface} from 'node:readline'
import {performance} from 'node:perf_hooks'
import {SendMessageRequest, Message} from '@a2a-js/sdk'
import {ClientFactory} from '@a2a-js/sdk/client'

const base = process.argv[2]
if (!/^http:\/\/127\.0\.0\.1:\d+$/.test(base)) throw Error('Loopback only')
const originalFetch = globalThis.fetch
let retired = false
globalThis.fetch = async (resource, options) => {
  const url = new URL(resource.url ?? resource)
  if (url.origin !== base) throw Error('Unexpected address')
  const response = await originalFetch(resource, {...options,redirect:'error'})
  if (response.status === 410 && url.pathname === '/a') retired = true
  return response
}
const discover = () => new ClientFactory().createFromUrl(base)
let client
for await (const line of createInterface({input:process.stdin})) {
  const {policy,ticket,id} = JSON.parse(line)
  if (ticket===1) client=undefined
  const request=SendMessageRequest.fromJSON({message:{
    messageId:id,role:'ROLE_USER',parts:[{text:id}]
  }})
  const begin=performance.now()
  let reply='',error=''
  retired=false
  try {
    if(!client || policy==='always' || (policy==='four' && (ticket-1)%4===0))
      client=await discover()
    let result
    try {
      result=await client.sendMessage(request)
    } catch(e) {
      if(policy!=='retry' || !retired) throw e
      client=await discover()
      result=await client.sendMessage(request)
    }
    reply=Message.toJSON(result).parts[0].text
  } catch(e) {
    error=retired?'retired':e.message
  }
  process.stdout.write(JSON.stringify({reply,error,ms:+(performance.now()-begin).toFixed(3)})+'\n')
}
