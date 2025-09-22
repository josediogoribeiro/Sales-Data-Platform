export interface Sales{

    state: string
    city: string
    latitude: number
    longitude: number
    id: number
}

export interface SalesData{
    query: Sales[];
}

export interface GraphQlCities{
    data: SalesData;
}