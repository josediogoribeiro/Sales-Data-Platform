import { NextRequest, NextResponse } from "next/server";

export async function POST(req: NextRequest) {
  try {
    const request_body = await req.json();
    const city = request_body?.search ?? "";

    const headers = {
      "content-type": "application/json",
    };

    const requestBody = {
      query: `query Query {
        query${city.length > 0 ? `(city: "${city}")` : ``} {
          id
          city
          state
          latitude
          longitude
        }
      }`,
    };

    console.log("Sending GraphQL Request:", requestBody);

    const options = {
      method: "POST",
      headers,
      body: JSON.stringify(requestBody),
    };

    const response = await fetch(`${process.env.GRAPHQL_API_BASE_URL}/graphql/graphql/`, options);

    if (!response.ok) {
      const errorText = await response.text();
      console.error("GraphQL API Error:", errorText);
      return NextResponse.json(
        { status: response.status, message: errorText },
          { status: response.status }
      );
    }

    const data = await response.json();
    console.log("GraphQL Response Data:", data);

    return NextResponse.json(data);
   }catch(e){
        console.log(e)
        return NextResponse.json({status: 500, message: e}, { status: 500  })
   }

}
