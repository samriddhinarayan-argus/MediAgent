import ReactMarkdown from 'react-markdown'
import type { Message } from './Chatbot'


export default function MessageBubble({ msg }: { msg: Message }) {
const isUser = msg.role === 'user'
return (
<div className={` mb-6 ${isUser ? 'text-right' : 'text-left'}`}>
<div className={`inline-block text-sm ${isUser ? 'bg-gray-900 text-white rounded-lg px-4 py-3' : 'bg-gray-900 text-white rounded-lg px-4 py-3'}`}>
<ReactMarkdown>{msg.content}</ReactMarkdown>
</div>
<div className={`text-xs mt-2  text-white ${isUser ? 'text-right' : 'text-left'}`}>{new Date(msg.ts).toLocaleTimeString()}</div>
</div>
)
}