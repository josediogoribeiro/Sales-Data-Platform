import { NextRequest, NextResponse } from 'next/server';

export async function PUT(req: NextRequest) {
    const request_body = await req.json();
    const id = req.nextUrl.pathname.split("/")[3];


    const headers = {
        'content-type': 'application/json',
    };


    const requestBody = {
        query: `mutation Updatesales {
            updatesales(id: "${id}", latitude: ${request_body.latitude}, longitude: ${request_body.longitude}) {
                sales {
                    id
                    city
                    state
                    latitude
                    longitude
                }
            }
        }`,
    };

    const options = {
        method: 'POST',
        headers,
        body: JSON.stringify(requestBody),
    };

    try {
        const promise = await fetch(`${process.env.GRAPHQL_API_BASE_URL}/graphql/graphql/`, options);

        if (!promise.ok) {
            console.error("Error status:", promise.statusText);
            return NextResponse.json({ status: promise.status, message: promise.statusText }, { status: promise.status });
        }

        const data = await promise.json();

        console.log("erro",data)

        if (data.errors) {
            console.error("GraphQL errors:", data.errors);
            return NextResponse.json({ status: 500, message: data.errors }, { status: 500 });
        }

        return NextResponse.json(data);
    } catch (e) {
        console.error("Request failed:", e);
        return NextResponse.json({ status: 500, message: "Internal server error" }, { status: 500 });
    }
}
