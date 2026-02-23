import React, { useState } from 'react';

function App() {
    const [tickets, setTickets] = useState([
        { id: 'BUG-101', title: 'Login fails on mobile', status: 'PENDING' },
        { id: 'BUG-102', title: 'Export button broken', status: 'ANALYZING' },
        { id: 'BUG-103', title: 'Fix spacing on landing page', status: 'READY' }
    ]);
    const [selectedTicket, setSelectedTicket] = useState(null);

    const getStatusBadge = (status) => {
        switch (status) {
            case 'PENDING': return <span className="px-2 py-1 text-xs font-semibold rounded bg-gray-600 text-gray-200">Pending</span>;
            case 'ANALYZING': return <span className="px-2 py-1 text-xs font-semibold rounded bg-yellow-600 text-yellow-100 animate-pulse">Analyzing...</span>;
            case 'READY': return <span className="px-2 py-1 text-xs font-semibold rounded bg-green-600 text-green-100">Ready for Review</span>;
            default: return status;
        }
    };

    return (
        <div className="min-h-screen bg-dark-900 text-gray-200 flex flex-col font-sans">
            <header className="px-6 py-4 bg-dark-800 border-b border-dark-700 flex justify-between items-center shadow-md">
                <h1 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-purple-500">Antigravity Mission Control</h1>
                <div className="flex gap-4">
                    <span className="text-sm text-gray-400">Environment: Regulatory Compliance Context</span>
                    <button className="btn-primary text-sm px-3 py-1">Simulate Webhook</button>
                </div>
            </header>

            <main className="flex-grow flex p-6 gap-6 h-[calc(100vh-73px)] overflow-hidden">
                {/* Incident Feed */}
                <section className="w-1/3 flex flex-col gap-4">
                    <h2 className="text-lg font-semibold tracking-wide text-gray-400 uppercase">Incident Feed</h2>
                    <div className="flex-grow overflow-y-auto pr-2 space-y-3">
                        {tickets.map(t => (
                            <div
                                key={t.id}
                                onClick={() => setSelectedTicket(t)}
                                className={`p-4 rounded-lg bg-dark-800 border cursor-pointer hover:border-primary-500 transition-colors ${selectedTicket?.id === t.id ? 'border-primary-500 ring-1 ring-primary-500' : 'border-dark-700'}`}
                            >
                                <div className="flex justify-between items-start mb-2">
                                    <span className="font-mono text-sm text-primary-500">{t.id}</span>
                                    {getStatusBadge(t.status)}
                                </div>
                                <h3 className="font-medium">{t.title}</h3>
                            </div>
                        ))}
                    </div>
                </section>

                {/* Editor View / Grounded Diff */}
                <section className="w-2/3 flex flex-col gap-4 bg-dark-800 rounded-lg border border-dark-700 p-6 overflow-hidden">
                    {selectedTicket ? (
                        <div className="h-full flex flex-col">
                            <div className="flex justify-between items-center mb-6">
                                <h2 className="text-2xl font-bold">{selectedTicket.id}: {selectedTicket.title}</h2>
                                {selectedTicket.status === 'READY' && (
                                    <button className="bg-green-600 hover:bg-green-700 text-white px-4 py-2 rounded-md font-semibold transition-colors shadow">
                                        Approve & Merge PR
                                    </button>
                                )}
                            </div>

                            <div className="flex-grow flex flex-col gap-4">
                                <div className="bg-dark-900 rounded p-4 font-mono text-sm overflow-x-auto border border-dark-600">
                                    <div className="text-gray-400 mb-2">// Pulled Context & Diff View</div>
                                    <div className="text-red-400">- onClick={'{'}handleExport{'}'}</div>
                                    <div className="text-green-400">+ onClick={'{'}async () =&gt; await handleExport(){'}'}</div>
                                </div>

                                <div className="mt-auto pt-4 border-t border-dark-700">
                                    <h4 className="text-sm font-semibold text-gray-400 mb-2">Verifiable Artifacts:</h4>
                                    <div className="flex gap-3">
                                        <span className="px-3 py-1 bg-dark-700 rounded text-sm hover:bg-dark-600 cursor-pointer transition-colors border border-dark-600">📄 Synthesis Plan</span>
                                        <span className="px-3 py-1 bg-dark-700 rounded text-sm hover:bg-dark-600 cursor-pointer transition-colors border border-dark-600">🧪 Automated Test Result</span>
                                    </div>
                                </div>
                            </div>
                        </div>
                    ) : (
                        <div className="h-full flex items-center justify-center text-gray-500">
                            Select a ticket to review Layer 2 Grounded Diff
                        </div>
                    )}
                </section>
            </main>
        </div>
    );
}

export default App;
