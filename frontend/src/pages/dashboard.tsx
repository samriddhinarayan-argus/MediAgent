import Topbar from '../components/Topbar/Topbar'
import Chatbot from '../components/Chatbot/Chatbot'

function Dashboard() {

    return ( 
        
        <div className="flex h-screen bg-gray-900">
<div className="flex-1 flex flex-col">
<Topbar />
 <main className="p-6 flex-1 overflow-hidden">
<div className="flex gap-6 h-full">
<section className="flex-1 flex flex-col">
<Chatbot />
</section>
</div>
</main>
</div>
 </div>
     );
}

export default Dashboard;