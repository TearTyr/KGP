import re,sys
root=sys.argv[1]
p=root+'/android/host/host.kv'; s=open(p).read()
probe='''
    to see(what):
        dot = ByteBuffer.allocate(4)
        GLES20.glReadPixels(100, 100, 1, 1, RGBA, BYTE, dot)
        Log.i(LOG, "{what}: {Integer.toHexString(dot.getInt(0))} error {GLES20.glGetError()}")
        GLES20.glClear(CLEAR)
    end

    to probe():
        Log.i(LOG, "driver {GLES20.glGetString(7936)} | {GLES20.glGetString(7937)} | {GLES20.glGetString(7938)}")
        GLES20.glViewport(0, 0, self.wide, self.high)
        GLES20.glClearColor(Float.parseFloat("0"), Float.parseFloat("0"), Float.parseFloat("1"), Float.parseFloat("1"))
        GLES20.glClear(CLEAR)
        self.see("only cleared, should be blue")
        red = "#version 300 es\\nprecision highp float;\\nout vec4 color;\\nvoid main() \\{ color = vec4(1, 0, 0, 1); \\}"
        p = GLES20.glCreateProgram()
        self.shader(p, VERTEX, "#version 300 es\\nvoid main() \\{ gl_Position = vec4(gl_VertexID == 1 ? 3. : -1., gl_VertexID == 2 ? 3. : -1., 0, 1); \\}")
        self.shader(p, FRAGMENT, red)
        GLES20.glLinkProgram(p)
        GLES20.glUseProgram(p)
        GLES20.glDrawArrays(4, 0, 3)
        self.see("number of the corner, plain")
        GLES30.glDrawArraysInstanced(4, 0, 3, 1)
        self.see("number of the corner, instanced")
        q = GLES20.glCreateProgram()
        self.shader(q, VERTEX, "#version 300 es\\nlayout(location = 0) in vec4 a;\\nvoid main() \\{ gl_Position = vec4(a.xy, 0, 1); \\}")
        self.shader(q, FRAGMENT, red)
        GLES20.glLinkProgram(q)
        GLES20.glUseProgram(q)
        names = IntBuffer.allocate(1)
        GLES20.glGenBuffers(1, names)
        GLES20.glBindBuffer(ARRAY, names.get(0))
        # three corners as bytes: -1 -1, 3 -1, -1 3
        list = Base64.decode("//8AAAP/AAD/AwAA", 0)
        GLES20.glBufferData(ARRAY, 12, ByteBuffer.wrap(list), DYNAMIC)
        GLES20.glEnableVertexAttribArray(0)
        GLES20.glVertexAttribPointer(0, 4, 5120, false, 4, 0)
        GLES20.glDrawArrays(4, 0, 3)
        self.see("corners from a buffer, plain")
        GLES30.glDrawArraysInstanced(4, 0, 3, 1)
        self.see("corners from a buffer, instanced")
        GLES20.glUseProgram(p)
        GLES20.glDrawArrays(4, 0, 3)
        self.see("number of the corner, plain, with a buffer bound")
        GLES30.glVertexAttribDivisor(0, 1)
        GLES30.glDrawArraysInstanced(4, 0, 3, 1)
        self.see("number of the corner, instanced, with a divisor")
        GLES30.glVertexAttribDivisor(0, 0)
        GLES20.glUseProgram(0)
        GLES20.glClearColor(Float.parseFloat("0"), Float.parseFloat("0"), Float.parseFloat("0"), Float.parseFloat("1"))
        GLES20.glClear(CLEAR)
    end
'''
a='    to start(order):\n'
assert s.count(a)==1
s=s.replace(a,probe.lstrip('\n')+'\n'+a+'        self.probe()\n')
open(p,'w').write(s)
p=root+'/android/host/names.txt'; s=open(p).read()
a='  static glGetError() int\n'
s=s.replace(a,a+'''  static glGetString(int) Text
  static glClearColor(float, float, float, float)
  static glDrawArrays(int, int, int)
  static glVertexAttribPointer(int, int, int, bool, int, int)
''',1)
open(p,'w').write(s)
s=open(p).read()
a='  complain(Text)\n'
assert s.count(a)==1
s=s.replace(a,a+'  see(Text)\n  probe()\n')
open(p,'w').write(s)
s=open(p).read()
s=s.replace('class java.nio.IntBuffer','class java.lang.Float: Object\n  static parseFloat(Text) float\nclass java.nio.IntBuffer',1)
open(p,'w').write(s)
