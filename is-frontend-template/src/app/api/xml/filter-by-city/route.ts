
import { NextRequest, NextResponse } from "next/server";
import { create } from "xmlbuilder2";

export async function POST(req: NextRequest) {
  const request_body = await req.json();
  const city = request_body?.city ?? "";

  const query = `
    query Query {
      query(city: "${city}") {
        id  
        city
        state
        latitude
        longitude
      }
    }
  `;

  const requestOptions = {
    method: "POST",
    body: JSON.stringify({ query }),
    headers: {
      "Content-Type": "application/json",
    },
  };

  try {

    const graphqlUrl = `${process.env.GRAPHQL_API_BASE_URL}/graphql/graphql/`;
    console.log("GraphQL URL:", graphqlUrl);
    console.log("GraphQL Query:", query);

    const response = await fetch(graphqlUrl, requestOptions);

    if (!response.ok) {
      console.error("GraphQL API Error:", response.statusText);
      return NextResponse.json({ message: response.statusText }, { status: response.status });
    }

    const result = await response.json();
    console.log("GraphQL Response:", result);

    if (result.errors) {
      throw new Error(result.errors[0].message);
    }


    const xmlDoc = create({ version: "1.0", encoding: "UTF-8" })
      .ele("cities");

    if (result?.data?.query) {
      result.data.query.forEach((city: any) => {
        xmlDoc
          .ele("city")
            .ele("id").txt(city.id).up()
          .ele("city").txt(city.city).up()
          .ele("state").txt(city.state).up()
          .ele("latitude").txt(city.latitude).up()
          .ele("longitude").txt(city.longitude).up()
          .up();
      });
    }

    const xmlData = xmlDoc.end({ prettyPrint: true });

    return new Response(xmlData, { headers: { "Content-Type": "text/xml" } });
  } catch (error: any) {
    console.error("Error during GraphQL request:", error.message);
    return NextResponse.json(
      { message: "Internal Server Error: " + (error.message || "Unknown error") },
      { status: 500 }
    );
  }
}