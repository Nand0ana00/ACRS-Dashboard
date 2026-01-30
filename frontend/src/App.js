import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { Line } from 'react-chartjs-2';
import './App.css';

function App() {
    const [events, setEvents] = useState([]);
    const [alerts, setAlerts] = useState([]);

    useEffect(() => {
        const fetchEvents = async () => {
            const res = await axios.get('http://localhost:8000/events');
            setEvents(res.data);
        };
        const fetchAlerts = async () => {
            const res = await axios.get('http://localhost:8000/alerts');
            setAlerts(res.data);
        };
        fetchEvents();
        fetchAlerts();
    }, []);

    // Placeholder for a chart
    const data = {
        labels: alerts.map(a => new Date(a.timestamp).toLocaleTimeString()),
        datasets: [{
            label: 'Threats Detected',
            data: alerts.map(a => 1), // Simple count
            borderColor: 'rgb(255, 99, 132)',
            backgroundColor: 'rgba(255, 99, 132, 0.5)',
        }],
    };

    return (
        <div className="App">
            <h1>ACRS Dashboard</h1>
            <div className="charts">
                <h2>Threat Trends</h2>
                <Line data={data} />
            </div>
            <div className="alerts-panel">
                <h2>Alerts</h2>
                <table>
                    <thead>
                        <tr>
                            <th>Time</th>
                            <th>Threat Type</th>
                            <th>Confidence</th>
                        </tr>
                    </thead>
                    <tbody>
                        {alerts.map(alert => (
                            <tr key={alert.id}>
                                <td>{new Date(alert.timestamp).toLocaleString()}</td>
                                <td>{alert.threat_type}</td>
                                <td>{alert.confidence.toFixed(2)}</td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
            {/* Add a component here to display SHAP plots */}
        </div>
    );
}

export default App;
