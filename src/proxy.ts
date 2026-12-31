import { NextResponse } from 'next/server'
import type { NextRequest } from 'next/server'
import { getToken } from 'next-auth/jwt'

export async function proxy(request: NextRequest) {
    const { pathname } = request.nextUrl
    if (!process.env.NEXT_PUBLIC_BAGISTO_ENDPOINT || !process.env.NEXT_PUBLIC_BAGISTO_STOREFRONT_KEY) {
        if (pathname.startsWith("/api/")) return NextResponse.json({error: "Demo mode"}, {status: 503});
        return NextResponse.redirect(new URL("/", request.url));
    }

    const restrictedPaths = ['/customer/login', '/customer/register']

    if (restrictedPaths.some((path) => pathname.startsWith(path))) {
        const token = await getToken({
            req: request,
            secret: process.env.NEXTAUTH_SECRET
        })

        if (token) {
            return NextResponse.redirect(new URL('/', request.url))
        }
    }

    return NextResponse.next()
}

export const config = {
    matcher: ['/api/:path*', '/customer/login', '/customer/register'],
}
