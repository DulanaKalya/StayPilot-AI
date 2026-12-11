import axios from "axios"


export const apiClient = axios.create({

    baseURL: "/api/v1",

    timeout: 180000,

    headers: {
        "Content-Type": "application/json",
        "X-StayPilot-Client": "web"
    }
})